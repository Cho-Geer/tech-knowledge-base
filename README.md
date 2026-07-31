# Tech Knowledge Base

個人向けのIT技術ナレッジベースです。RAG検索とエージェント呼び出しに対応しています。

## ディレクトリ構成

```
tech-knowledge-base/
├── knowledge/              # ナレッジドキュメント（コア）
│   ├── backend/            # バックエンド技術
│   │   ├── nestjs/         # NestJSフレームワーク
│   │   ├── python/         # Python
│   │   ├── go/             # Go言語
│   │   └── database/       # データベース
│   ├── frontend/           # フロントエンド技術
│   │   ├── react/          # React
│   │   ├── vue/            # Vue.js
│   │   └── angular/        # Angular
│   ├── devops/             # DevOps
│   │   ├── docker/         # Docker
│   │   ├── kubernetes/     # Kubernetes
│   │   └── cicd/           # CI/CD
│   ├── ai/                 # 人工知能
│   │   ├── llm/            # 大規模言語モデル
│   │   ├── rag/            # RAG技術
│   │   └── prompt-engineering/  # プロンプトエンジニアリング
│   └── architecture/       # アーキテクチャ設計
│       ├── microservices/  # マイクロサービス
│       ├── ddd/            # ドメイン駆動設計
│       └── system-design/  # システム設計
├── .rag/                   # RAGシステム（ローカル生成）
│   ├── vector_db/          # ベクターデータベース
│   └── index.json          # インデックスマッピング
├── scripts/                # ユーティリティスクリプト
│   ├── build_index.py      # ベクターインデックスの構築
│   └── search.py           # ローカル検索
├── skill/                  # Agent Skill
│   └── tech-knowledge-base/
│       └── SKILL.md
└── docs/                   # GitHub Pagesサイト
```

## ドキュメントテンプレート

各ナレッジエントリは以下のテンプレートを使用します。

```markdown
---
id: "unique-id"
title: "タイトル"
category: "backend/nestjs"
tags: ["tag1", "tag2"]
difficulty: "beginner|intermediate|advanced"
created: "2025-04-18"
updated: "2025-04-18"
related: ["related-id-1", "related-id-2"]
---

# タイトル

## 適用シーン

## コア内容

## 重要ポイント

## よくある落とし穴

## 参考文献
```

## RAG検索

### インデックスの構築

```bash
python scripts/build_index.py
```

### ナレッジ検索

```bash
python scripts/search.py "検索したい内容"
```

## エージェント呼び出し

エージェントは技術的な質問を自動認識し、本ナレッジベースを検索します。

手動呼び出し：
- `"ナレッジベースを検索：NestJSの例外処理"`
- `"ナレッジベースに基づき、ベストプラクティスを推薦"`

## GitHubへの同期

```bash
git add .
git commit -m "ナレッジベースを更新"
git push origin main
```

## ライセンス

MIT

---

## 他言語版

- [日本語版 (README.md)](README.md)
- [English (README.en.md)](README.en.md)
- [中文版 (README.zh.md)](README.zh.md)
