---
name: tech-knowledge-base
description: Access and retrieve technical knowledge from the personal IT knowledge base. Use when answering technical questions about backend development (NestJS/Python/Go), frontend development (React/Vue/Angular), DevOps (Docker/Kubernetes/CI/CD), AI/LLM, or system architecture. Automatically invoked when the user asks about best practices, code patterns, error handling, or specific technology implementations.
---

# Tech Knowledge Base

This skill enables the agent to access and utilize the user's personal IT technical knowledge base for answering questions and providing recommendations.

## Knowledge Base Structure

The knowledge base is organized into the following categories:

- **backend/**: Backend development technologies
  - `nestjs/`: NestJS framework patterns and best practices
  - `python/`: Python development
  - `go/`: Go language development
  - `database/`: Database design and optimization

- **frontend/**: Frontend development technologies
  - `react/`: React ecosystem
  - `vue/`: Vue.js ecosystem
  - `angular/`: Angular framework

- **devops/**: DevOps and deployment
  - `docker/`: Containerization
  - `kubernetes/`: Container orchestration
  - `cicd/`: Continuous integration/deployment

- **ai/**: Artificial intelligence
  - `llm/`: Large language models
  - `rag/`: Retrieval-augmented generation
  - `prompt-engineering/`: Prompt design and optimization

- **architecture/**: System architecture
  - `microservices/`: Microservices architecture
  - `ddd/`: Domain-driven design
  - `system-design/`: Distributed system design

## When to Use This Skill

Automatically apply this skill when:

1. User asks about specific technology implementations
2. User requests best practices or code patterns
3. User encounters errors and needs solutions
4. User wants to compare different approaches
5. User asks about architecture decisions
6. User mentions keywords like:
   - "NestJS", "React", "Vue", "Angular"
   - "Docker", "Kubernetes", "CI/CD"
   - "RAG", "LLM", "embedding"
   - "microservices", "DDD", "system design"
   - "best practice", "pattern", "how to"

## How to Use

### Step 1: Identify the Query Type

Determine what the user is asking:
- **Specific question**: "How to handle exceptions in NestJS?"
- **Best practice**: "What's the best way to implement RAG?"
- **Error solution**: "How to fix Docker container networking issues?"
- **Comparison**: "Should I use PostgreSQL or MongoDB?"

### Step 2: Search the Knowledge Base

Use the search script to find relevant documents:

```bash
python C:/Users/USER/Documents/Knowledge/tech-knowledge-base/scripts/search.py "query"
```

Or search by category/tag:
```bash
python C:/Users/USER/Documents/Knowledge/tech-knowledge-base/scripts/search.py --category backend/nestjs
python C:/Users/USER/Documents/Knowledge/tech-knowledge-base/scripts/search.py --tag error-handling
```

### Step 3: Read Relevant Documents

Read the full content of the most relevant documents:

```bash
cat C:/Users/USER/Documents/Knowledge/tech-knowledge-base/knowledge/backend/nestjs/exception-filter.md
```

### Step 4: Provide Answer

Synthesize the information and provide:
1. Direct answer to the question
2. Code examples from the knowledge base
3. Key points and best practices
4. Common pitfalls to avoid
5. Related topics for further reading

## Response Format

When using knowledge base information, format your response as:

```
Based on the knowledge base:

## [Topic]

[Direct answer with explanation]

### Code Example
```[language]
[Code from knowledge base]
```

### Key Points
- [Point 1]
- [Point 2]
- [Point 3]

### Common Pitfalls
❌ [What not to do]
✅ [What to do instead]

### Related Topics
- [[related-id-1|Related topic 1]]
- [[related-id-2|Related topic 2]]
```

## Examples

### Example 1: Specific Question

**User**: "How should I handle exceptions in NestJS?"

**Action**:
1. Search: `python search.py "NestJS exception handling"`
2. Read: `knowledge/backend/nestjs/exception-filter.md`
3. Provide answer with code examples

### Example 2: Best Practice Request

**User**: "What's the best embedding model for RAG?"

**Action**:
1. Search: `python search.py "RAG embedding model"`
2. Read: `knowledge/ai/rag/embedding-models.md`
3. Provide comparison and recommendations

### Example 3: Error Solution

**User**: "My Docker containers can't communicate"

**Action**:
1. Search: `python search.py "Docker networking"`
2. Search by tag: `python search.py --tag docker`
3. Provide troubleshooting steps

## Index Maintenance

The knowledge base index should be rebuilt when:
- New documents are added
- Existing documents are updated
- Before important queries to ensure freshness

Rebuild index:
```bash
python C:/Users/USER/Documents/Knowledge/tech-knowledge-base/scripts/build_index.py
```

## Knowledge Base Location

- **Base Path**: `C:/Users/USER/Documents/Knowledge/tech-knowledge-base/`
- **Documents**: `knowledge/`
- **Index**: `.rag/index.json`
- **Scripts**: `scripts/`

## GitHub Integration

The knowledge base is synced to GitHub:
- Repository: [User's GitHub repo]
- Changes should be committed and pushed regularly
- GitHub Pages can be enabled for web access
