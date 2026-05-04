# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

LLM Wiki — a compounding knowledge base powered by Claude (inspired by Karpathy's LLM Wiki pattern).
Sources are ingested by Claude and stored as structured Markdown wiki pages.

## Common Commands

```bash
uv run python main.py ingest sources/my-article.md   # Ingest a source file
uv run python main.py query "What is a transformer?"  # Ask a question
uv run python main.py lint                            # Check wiki health

uv run pytest                                         # Run tests
uv run python main.py --help                          # Show all commands
```

## Architecture

```
sources/   — raw input documents (user-managed, never modified by the app)
wiki/      — LLM-generated Markdown pages (auto-managed)
  index.md — auto-rebuilt catalog of all pages after every ingest
  log.md   — append-only record of all ingest/query operations
schema.md  — instructions to Claude on how to structure wiki pages
main.py    — CLI entry point (typer): ingest / query / lint
```

**Ingest flow** (`ingest` command):
1. Ask Claude which pages to create/update (returns JSON list)
2. For each page: Claude writes/merges content, saved to `wiki/<name>.md`
3. `index.md` is rebuilt from all wiki pages

**Query flow** (`query` command):
1. Ask Claude which pages in `index.md` are relevant
2. Read those pages, ask Claude to synthesize an answer (streamed)

**Lint flow** (`lint` command): sends all wiki pages to Claude for a health check.

## Key Files

- `main.py` — all CLI logic; `MODEL` constant controls which Claude model is used
- `schema.md` — edit this to change how Claude structures wiki pages
