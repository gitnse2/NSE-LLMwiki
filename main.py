#!/usr/bin/env python3
import json
import re
import difflib
import datetime
from pathlib import Path

import typer
import anthropic

app = typer.Typer(help="LLM Wiki — a compounding knowledge base powered by Claude.")
client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-6"

WIKI_DIR = Path("wiki")
SOURCES_DIR = Path("sources")
INDEX_FILE = WIKI_DIR / "index.md"
LOG_FILE = WIKI_DIR / "log.md"
SCHEMA_FILE = Path("schema.md")


def _ensure_dirs():
    WIKI_DIR.mkdir(exist_ok=True)
    SOURCES_DIR.mkdir(exist_ok=True)
    if not INDEX_FILE.exists():
        INDEX_FILE.write_text("# Wiki Index\n\nNo pages yet.\n")
    if not LOG_FILE.exists():
        LOG_FILE.write_text("# Log\n\n")


def _schema() -> str:
    return SCHEMA_FILE.read_text() if SCHEMA_FILE.exists() else ""


def _append_log(entry: str):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    existing = LOG_FILE.read_text()
    LOG_FILE.write_text(existing + f"\n### {ts}\n{entry}\n")


def _rebuild_index():
    pages = sorted(p for p in WIKI_DIR.glob("*.md") if p.name not in ("index.md", "log.md"))
    lines = ["# Wiki Index\n"]
    for page in pages:
        first = next((l.lstrip("#").strip() for l in page.read_text().splitlines() if l.strip()), page.stem)
        lines.append(f"- [{page.stem}]({page.name}) — {first}")
    INDEX_FILE.write_text("\n".join(lines) + "\n")


@app.command()
def ingest(source: Path = typer.Argument(..., help="Path to source file to ingest")):
    """Ingest a source document into the wiki."""
    _ensure_dirs()
    if not source.exists():
        typer.echo(f"Error: {source} not found", err=True)
        raise typer.Exit(1)

    source_text = source.read_text()
    index_text = INDEX_FILE.read_text()
    schema_text = _schema()
    system = f"You maintain a structured wiki. Schema:\n{schema_text}" if schema_text else "You maintain a structured wiki."

    # Step 1: decide which pages to create/update
    typer.echo(f"Analyzing {source.name}...")
    plan_resp = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=system,
        messages=[{
            "role": "user",
            "content": (
                f"Current wiki index:\n{index_text}\n\n"
                f"New source ({source.name}):\n{source_text}\n\n"
                "Which wiki pages should be created or updated?\n"
                "Reply with a JSON array only (no markdown fences):\n"
                '[{"filename": "example.md", "action": "create|update"}, ...]'
            )
        }]
    )

    raw = plan_resp.content[0].text.strip()
    if raw.startswith("```"):
        raw = "\n".join(raw.split("\n")[1:-1])
    try:
        plan = json.loads(raw)
    except json.JSONDecodeError as e:
        typer.echo(f"Failed to parse plan: {e}\nResponse was:\n{raw}", err=True)
        raise typer.Exit(1)

    pages_written = []
    for item in plan:
        filename = item.get("filename", "")
        if not filename.endswith(".md"):
            filename += ".md"
        action = item.get("action", "create")

        page_path = WIKI_DIR / filename
        existing = page_path.read_text() if (action == "update" and page_path.exists()) else None

        typer.echo(f"  {'Updating' if existing else 'Creating'} {filename}...")
        resp = client.messages.create(
            model=MODEL,
            max_tokens=2048,
            system=system,
            messages=[{
                "role": "user",
                "content": (
                    f"Source document ({source.name}):\n{source_text}\n\n"
                    + (f"Existing wiki page to update:\n{existing}\n\n" if existing else "")
                    + f"Write the {'updated' if existing else 'new'} wiki page `{filename}` in clean markdown. "
                    "Use [[page-name]] syntax for cross-references. Be concise and factual."
                )
            }]
        )
        page_path.write_text(resp.content[0].text)
        pages_written.append(filename)

    _rebuild_index()
    _append_log(f"Ingested: {source.name}\nPages: {', '.join(pages_written)}")
    typer.echo(f"\nDone — {len(pages_written)} page(s) written.")


@app.command()
def query(question: str = typer.Argument(..., help="Question to ask the wiki")):
    """Ask a question answered from wiki pages."""
    _ensure_dirs()
    index_text = INDEX_FILE.read_text()

    # Step 1: find relevant pages
    find_resp = client.messages.create(
        model=MODEL,
        max_tokens=256,
        messages=[{
            "role": "user",
            "content": (
                f"Wiki index:\n{index_text}\n\n"
                f"Question: {question}\n\n"
                "List filenames of the most relevant wiki pages, one per line. "
                "Only .md filenames, nothing else."
            )
        }]
    )

    relevant = [
        line.strip()
        for line in find_resp.content[0].text.strip().splitlines()
        if line.strip().endswith(".md")
    ]

    context = ""
    for fname in relevant:
        fpath = WIKI_DIR / fname
        if fpath.exists():
            context += f"\n\n---\n# {fname}\n{fpath.read_text()}"

    if not context:
        typer.echo("No relevant wiki pages found.")
        return

    typer.echo()
    with client.messages.stream(
        model=MODEL,
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": (
                f"Answer this question using only the wiki pages below.\n\n"
                f"Question: {question}\n\n"
                f"Wiki pages:{context}"
            )
        }]
    ) as stream:
        for text in stream.text_stream:
            typer.echo(text, nl=False)
    typer.echo("\n")

    _append_log(f"Query: {question}\nPages used: {', '.join(relevant)}")


@app.command()
def lint():
    """Check the wiki for issues: contradictions, broken links, orphan pages."""
    _ensure_dirs()
    pages = [p for p in sorted(WIKI_DIR.glob("*.md")) if p.name not in ("index.md", "log.md")]

    if not pages:
        typer.echo("No wiki pages to lint.")
        return

    all_content = "\n\n".join(f"---\n# {p.name}\n{p.read_text()}" for p in pages)

    typer.echo("Linting wiki...\n")
    with client.messages.stream(
        model=MODEL,
        max_tokens=2048,
        messages=[{
            "role": "user",
            "content": (
                "Review these wiki pages and report:\n"
                "1. Contradictions between pages\n"
                "2. Broken [[links]] pointing to non-existent pages\n"
                "3. Orphan pages (never referenced by other pages)\n"
                "4. Incomplete or stub sections\n\n"
                f"Pages:\n{all_content}"
            )
        }]
    ) as stream:
        for text in stream.text_stream:
            typer.echo(text, nl=False)
    typer.echo()


@app.command()
def graph():
    """Generate a Mermaid link graph of the wiki and embed it in README.md."""
    _ensure_dirs()
    pages = [p for p in sorted(WIKI_DIR.glob("*.md")) if p.name not in ("index.md", "log.md")]

    if not pages:
        typer.echo("No wiki pages to graph.")
        return

    existing = {p.stem for p in pages}
    link_pattern = re.compile(r"\[\[([^\]]+)\]\]")

    edges: set[tuple[str, str]] = set()
    for page in pages:
        for link in link_pattern.findall(page.read_text()):
            if link in existing and link != page.stem:
                edges.add((page.stem, link))

    def node_id(name: str) -> str:
        return name.replace("-", "_")

    lines = ["graph TD"]
    for src, dst in sorted(edges):
        lines.append(f'    {node_id(src)}["{src}"] --> {node_id(dst)}["{dst}"]')

    mermaid_block = "```mermaid\n" + "\n".join(lines) + "\n```"
    section = f"<!-- WIKI-GRAPH-START -->\n{mermaid_block}\n<!-- WIKI-GRAPH-END -->"

    readme_path = Path("README.md")
    content = readme_path.read_text()

    if "<!-- WIKI-GRAPH-START -->" in content:
        content = re.sub(
            r"<!-- WIKI-GRAPH-START -->.*?<!-- WIKI-GRAPH-END -->",
            section,
            content,
            flags=re.DOTALL,
        )
    else:
        content = content.rstrip() + f"\n\n## Wiki Knowledge Graph\n\n{section}\n"

    readme_path.write_text(content)
    typer.echo(f"README.md updated — {len(edges)} link(s) visualized.")


@app.command("fix-links")
def fix_links(
    dry_run: bool = typer.Option(False, "--dry-run", help="Show fixes without applying them"),
):
    """Auto-fix broken [[links]] by matching to the closest existing page name."""
    _ensure_dirs()
    pages = [p for p in sorted(WIKI_DIR.glob("*.md")) if p.name not in ("index.md", "log.md")]

    if not pages:
        typer.echo("No wiki pages to fix.")
        return

    existing = {p.stem for p in pages}
    link_pattern = re.compile(r"\[\[([^\]]+)\]\]")
    total_fixed = 0
    total_unresolved = 0

    for page in pages:
        content = page.read_text()
        broken = [l for l in link_pattern.findall(content) if l not in existing]
        if not broken:
            continue

        new_content = content
        for link in dict.fromkeys(broken):  # deduplicate while preserving order
            matches = difflib.get_close_matches(link, existing, n=1, cutoff=0.5)
            if matches:
                best = matches[0]
                typer.echo(f"  {page.name}: [[{link}]] → [[{best}]]")
                if not dry_run:
                    new_content = new_content.replace(f"[[{link}]]", f"[[{best}]]")
                total_fixed += 1
            else:
                typer.echo(f"  {page.name}: [[{link}]] — no close match found", err=True)
                total_unresolved += 1

        if not dry_run and new_content != content:
            page.write_text(new_content)

    if total_fixed == 0 and total_unresolved == 0:
        typer.echo("No broken links found.")
        return

    verb = "Would fix" if dry_run else "Fixed"
    typer.echo(f"\n{verb} {total_fixed} link(s).", color=True)
    if total_unresolved:
        typer.echo(f"Could not resolve {total_unresolved} link(s) — consider creating those pages.")


if __name__ == "__main__":
    app()
