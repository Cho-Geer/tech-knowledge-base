# Tech Knowledge Base

A personal IT knowledge base with RAG retrieval and Agent invocation support.

## Directory Structure

```
tech-knowledge-base/
├── knowledge/              # Knowledge documents (core)
│   ├── backend/            # Backend technologies
│   │   ├── nestjs/         # NestJS framework
│   │   ├── python/         # Python
│   │   ├── go/             # Go language
│   │   └── database/       # Databases
│   ├── frontend/           # Frontend technologies
│   │   ├── react/          # React
│   │   ├── vue/            # Vue.js
│   │   └── angular/        # Angular
│   ├── devops/             # DevOps
│   │   ├── docker/         # Docker
│   │   ├── kubernetes/     # Kubernetes
│   │   └── cicd/           # CI/CD
│   ├── ai/                 # Artificial Intelligence
│   │   ├── llm/            # Large Language Models
│   │   ├── rag/            # RAG techniques
│   │   └── prompt-engineering/  # Prompt engineering
│   └── architecture/       # Architecture design
│       ├── microservices/  # Microservices
│       ├── ddd/            # Domain-Driven Design
│       └── system-design/  # System design
├── .rag/                   # RAG system (locally generated)
│   ├── vector_db/          # Vector database
│   └── index.json          # Index mapping
├── scripts/                # Utility scripts
│   ├── build_index.py      # Build vector index
│   └── search.py           # Local search
├── skill/                  # Agent Skill
│   └── tech-knowledge-base/
│       └── SKILL.md
└── docs/                   # GitHub Pages site
```

## Document Template

Every knowledge entry uses the following template:

```markdown
---
id: "unique-id"
title: "Title"
category: "backend/nestjs"
tags: ["tag1", "tag2"]
difficulty: "beginner|intermediate|advanced"
created: "2025-04-18"
updated: "2025-04-18"
related: ["related-id-1", "related-id-2"]
---

# Title

## When to Use

## Core Content

## Key Takeaways

## Common Pitfalls

## Further Reading
```

## RAG Retrieval

### Build Index

```bash
python scripts/build_index.py
```

### Search Knowledge

```bash
python scripts/search.py "your question"
```

## Agent Invocation

The Agent automatically recognizes technical questions and queries this knowledge base.

Manual invocation:
- `"Query knowledge base: NestJS exception handling"`
- `"Recommend best practices based on the knowledge base"`

## Sync to GitHub

```bash
git add .
git commit -m "Update knowledge base"
git push origin main
```

## License

MIT

---

## Other Languages

- [中文版 (README.md)](README.md)
- [English (README.en.md)](README.en.md)
- [中文版本 (README.zh.md)](README.zh.md)
