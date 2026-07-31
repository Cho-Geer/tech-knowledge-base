# Tech Knowledge Base

个人 IT 技术知识库，支持 RAG 检索和 Agent 调用。

## 目录结构

```
tech-knowledge-base/
├── knowledge/              # 知识文档（核心）
│   ├── backend/            # 后端技术
│   │   ├── nestjs/         # NestJS 框架
│   │   ├── python/         # Python
│   │   ├── go/             # Go 语言
│   │   └── database/       # 数据库
│   ├── frontend/           # 前端技术
│   │   ├── react/          # React
│   │   ├── vue/            # Vue.js
│   │   └── angular/        # Angular
│   ├── devops/             # DevOps
│   │   ├── docker/         # Docker
│   │   ├── kubernetes/     # Kubernetes
│   │   └── cicd/           # CI/CD
│   ├── ai/                 # 人工智能
│   │   ├── llm/            # 大语言模型
│   │   ├── rag/            # RAG 技术
│   │   └── prompt-engineering/  # 提示工程
│   └── architecture/       # 架构设计
│       ├── microservices/  # 微服务
│       ├── ddd/            # 领域驱动设计
│       └── system-design/  # 系统设计
├── .rag/                   # RAG 系统（本地生成）
│   ├── vector_db/          # 向量数据库
│   └── index.json          # 索引映射
├── scripts/                # 工具脚本
│   ├── build_index.py      # 构建向量索引
│   └── search.py           # 本地检索
├── skill/                  # Agent Skill
│   └── tech-knowledge-base/
│       └── SKILL.md
└── docs/                   # GitHub Pages 站点
```

## 文档模板

每个知识条目使用以下模板：

```markdown
---
id: "unique-id"
title: "标题"
category: "backend/nestjs"
tags: ["tag1", "tag2"]
difficulty: "beginner|intermediate|advanced"
created: "2025-04-18"
updated: "2025-04-18"
related: ["related-id-1", "related-id-2"]
---

# 标题

## 适用场景

## 核心内容

## 关键要点

## 常见坑点

## 延伸阅读
```

## RAG 检索

### 构建索引

```bash
python scripts/build_index.py
```

### 搜索知识

```bash
python scripts/search.py "你的问题"
```

## Agent 调用

Agent 会自动识别技术问题并查询本知识库。

手动调用：
- `"查询知识库: NestJS 异常处理"`
- `"根据知识库，推荐最佳实践"`

## 同步到 GitHub

```bash
git add .
git commit -m "更新知识库"
git push origin main
```

## 许可证

MIT
