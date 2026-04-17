---
id: "rag-embedding-models"
title: "RAG 嵌入模型选型指南"
category: "ai/rag"
tags: ["embedding", "vector", "rag", "llm", "model-selection"]
difficulty: "intermediate"
created: "2025-04-18"
updated: "2025-04-18"
related: ["vector-databases", "rag-architecture", "text-chunking"]
---

# RAG 嵌入模型选型指南

## 适用场景

- 构建 RAG（检索增强生成）系统
- 需要选择文本嵌入模型
- 比较不同模型的性能与成本
- 多语言场景下的模型选择

## 核心内容

### 主流嵌入模型对比

| 模型 | 维度 | 上下文长度 | 特点 | 适用场景 |
|------|------|-----------|------|----------|
| **text-embedding-3-small** | 1536 | 8192 | OpenAI 出品，性价比高 | 通用场景，成本敏感 |
| **text-embedding-3-large** | 3072 | 8192 | 最高性能 | 高精度要求 |
| **text-embedding-ada-002** | 1536 | 8192 | 旧版，不推荐新项目使用 | 维护旧系统 |
| **BGE-M3** | 1024 | 8192 | 开源，多语言支持好 | 中文场景，离线部署 |
| **E5-Mistral** | 4096 | 32768 | 长文本支持 | 长文档处理 |
| **GTE-large** | 1024 | 512 | 轻量快速 | 实时性要求高 |

### OpenAI Embedding 使用

```typescript
import OpenAI from 'openai';

const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

async function getEmbedding(text: string): Promise<number[]> {
  const response = await openai.embeddings.create({
    model: 'text-embedding-3-small',
    input: text,
    encoding_format: 'float',
  });
  
  return response.data[0].embedding;
}

// 批量处理
async function getEmbeddings(texts: string[]): Promise<number[][]> {
  const response = await openai.embeddings.create({
    model: 'text-embedding-3-small',
    input: texts,
  });
  
  return response.data.map(d => d.embedding);
}
```

### 本地模型（BGE-M3）

```python
from FlagEmbedding import BGEM3FlagModel

model = BGEM3FlagModel('BAAI/bge-m3', use_fp16=True)

# 编码文本
sentences = ["样例文本", "Another example"]
embeddings = model.encode(sentences, batch_size=12)['dense_vecs']

# 相似度计算
similarity = embeddings[0] @ embeddings[1]
```

### 多语言支持对比

```typescript
// 测试不同语言的嵌入质量
const testSentences = {
  chinese: ["机器学习", "深度学习", "神经网络"],
  english: ["machine learning", "deep learning", "neural network"],
  japanese: ["機械学習", "深層学習", "ニューラルネットワーク"],
};

// BGE-M3 在多语言场景下表现优异
// text-embedding-3 系列在英文场景下更好
```

## 关键要点

1. **维度选择**：
   - 1536 维：平衡性能和存储
   - 3072 维：最高精度，存储成本翻倍
   - 768 维：轻量级应用

2. **上下文长度**：
   - 512：短文本（句子级别）
   - 2048：中等长度（段落级别）
   - 8192+：长文档（整篇文章）

3. **成本考虑**：
   - OpenAI：按 token 计费，$0.02/1M tokens (small)
   - 本地模型：一次性硬件成本，适合高频调用

## 常见坑点

❌ **混用不同模型**：
```typescript
// 错误！查询和文档使用不同模型
const docEmbedding = await openai.embeddings.create({ model: 'text-embedding-3-small' });
const queryEmbedding = await openai.embeddings.create({ model: 'text-embedding-3-large' });
// 向量空间不一致，无法正确匹配
```

✅ **正确做法**：
```typescript
// 始终使用同一模型
const MODEL = 'text-embedding-3-small';
const docEmbedding = await openai.embeddings.create({ model: MODEL });
const queryEmbedding = await openai.embeddings.create({ model: MODEL });
```

❌ **忽略文本截断**：
```typescript
// 错误！超长文本会被截断，丢失信息
const longText = "...".repeat(10000);  // 远超上下文限制
const embedding = await getEmbedding(longText);
```

✅ **正确做法**：
```typescript
// 先分块再嵌入
const chunks = splitIntoChunks(longText, { maxLength: 8000 });
const embeddings = await Promise.all(chunks.map(getEmbedding));
```

## 性能优化

### 批量处理

```typescript
// 批量处理比单条快 10-20 倍
async function batchEmbed(texts: string[], batchSize = 100) {
  const results: number[][] = [];
  
  for (let i = 0; i < texts.length; i += batchSize) {
    const batch = texts.slice(i, i + batchSize);
    const embeddings = await getEmbeddings(batch);
    results.push(...embeddings);
  }
  
  return results;
}
```

### 缓存策略

```typescript
import { createHash } from 'crypto';

class EmbeddingCache {
  private cache = new Map<string, number[]>();
  
  async get(text: string): Promise<number[]> {
    const key = createHash('md5').update(text).digest('hex');
    
    if (this.cache.has(key)) {
      return this.cache.get(key)!;
    }
    
    const embedding = await getEmbedding(text);
    this.cache.set(key, embedding);
    return embedding;
  }
}
```

## 延伸阅读

- [OpenAI Embedding 文档](https://platform.openai.com/docs/guides/embeddings)
- [BGE-M3 GitHub](https://github.com/FlagOpen/FlagEmbedding)
- [[vector-databases|向量数据库选型]]
- [[text-chunking|文本分块策略]]

## 版本历史

| 日期 | 版本 | 变更内容 |
|------|------|----------|
| 2025-04-18 | 1.0.0 | 初始版本 |
