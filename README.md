# LLM Wiki

Claudeが文書を自動的に整理・蓄積するWikiシステムです。
[Andrej Karpathyの LLM Wiki パターン](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)に基づいています。

## 概念

```
sources/ (入力文書) → Claude → wiki/ (構造化された知識)
```

記事を取り込むたびにWikiが育ち、複数の記事にまたがる知識が自動的に統合されます。

## セットアップ

```bash
# 依存関係のインストール
uv sync

# ANTHROPIC_API_KEY の設定（未設定の場合）
export ANTHROPIC_API_KEY="sk-ant-..."
```

## コマンド

### `ingest` — 文書を取り込む

```bash
uv run python main.py ingest sources/my-article.md
```

- `sources/` に置いたMarkdownやテキストファイルをClaudeが読み込みます
- 関連するWikiページを自動的に作成・更新します
- `wiki/index.md` と `wiki/log.md` が自動更新されます

### `query` — 質問する

```bash
uv run python main.py query "トランスフォーマーの仕組みは？"
```

- Wikiに蓄積された知識を元に回答します
- 複数ページの情報をまとめて答えます

### `lint` — 健全性チェック

```bash
uv run python main.py lint
```

以下の問題を検出してレポートします：
- ページ間の矛盾
- リンク切れ (`[[link]]` が存在しないページを参照)
- 孤立ページ（どこからも参照されていないページ）
- 未完成・スタブなセクション

### `fix-links` — リンク切れを自動修正

```bash
uv run python main.py fix-links            # 修正を適用
uv run python main.py fix-links --dry-run  # 確認のみ（変更なし）
```

- `[[broken-link]]` を最も近いファイル名に自動修正します
- `--dry-run` で修正内容を事前確認できます

## ディレクトリ構成

```
.
├── sources/          # 取り込む元文書を置く場所（手動管理）
├── wiki/             # Claudeが自動管理するWikiページ
│   ├── index.md      # 全ページのカタログ（自動生成）
│   ├── log.md        # 操作ログ（自動追記）
│   └── *.md          # 各トピックのWikiページ
├── schema.md         # WikiページのスタイルをClaudeに指示する設定ファイル
├── main.py           # CLIエントリーポイント
└── CLAUDE.md         # Claude Code向けのプロジェクト説明
```

## 推奨ワークフロー

```bash
# 1. 記事を取り込む
uv run python main.py ingest sources/新しい記事.md

# 2. 知識が蓄積されたら質問する
uv run python main.py query "知りたいこと"

# 3. 定期的にWikiの健全性をチェック
uv run python main.py lint

# 4. リンク切れを修正
uv run python main.py fix-links
```

## Wikiのカスタマイズ

`schema.md` を編集することで、Claudeがページを整理する方法を変更できます。
例：ページの命名規則、セクション構成、重視するトピックなど。

## Wiki Knowledge Graph

<!-- WIKI-GRAPH-START -->
```mermaid
graph TD
    multimodal_ai["multimodal-ai"] --> vision_language_models["vision-language-models"]
    multimodal_ai["multimodal-ai"] --> vlm_cloud_services_comparison["vlm-cloud-services-comparison"]
    vision_language_models["vision-language-models"] --> multimodal_ai["multimodal-ai"]
    vision_language_models["vision-language-models"] --> vlm_business_use_cases["vlm-business-use-cases"]
    vision_language_models["vision-language-models"] --> vlm_cloud_services_comparison["vlm-cloud-services-comparison"]
    vlm_business_use_cases["vlm-business-use-cases"] --> multimodal_ai["multimodal-ai"]
    vlm_business_use_cases["vlm-business-use-cases"] --> vision_language_models["vision-language-models"]
    vlm_business_use_cases["vlm-business-use-cases"] --> vlm_cloud_services_comparison["vlm-cloud-services-comparison"]
    vlm_cloud_services_comparison["vlm-cloud-services-comparison"] --> vision_language_models["vision-language-models"]
    vlm_cloud_services_comparison["vlm-cloud-services-comparison"] --> vlm_business_use_cases["vlm-business-use-cases"]
    vlm_cloud_services_comparison["vlm-cloud-services-comparison"] --> vlm_implementation_pitfalls["vlm-implementation-pitfalls"]
    vlm_implementation_pitfalls["vlm-implementation-pitfalls"] --> multimodal_ai["multimodal-ai"]
    vlm_implementation_pitfalls["vlm-implementation-pitfalls"] --> vision_language_models["vision-language-models"]
    vlm_implementation_pitfalls["vlm-implementation-pitfalls"] --> vlm_cloud_services_comparison["vlm-cloud-services-comparison"]
```
<!-- WIKI-GRAPH-END -->
