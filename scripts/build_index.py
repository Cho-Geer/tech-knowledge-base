#!/usr/bin/env python3
"""
RAG 索引构建脚本
扫描知识库文档，生成向量索引
"""

import os
import json
import re
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

# 配置
KNOWLEDGE_DIR = Path(__file__).parent.parent / "knowledge"
RAG_DIR = Path(__file__).parent.parent / ".rag"
INDEX_FILE = RAG_DIR / "index.json"


def parse_frontmatter(content: str) -> Dict[str, Any]:
    """解析 Markdown 前置元数据"""
    pattern = r'^---\s*\n(.*?)\n---\s*\n'
    match = re.match(pattern, content, re.DOTALL)
    
    if not match:
        return {}
    
    frontmatter = match.group(1)
    metadata = {}
    
    # 简单 YAML 解析
    for line in frontmatter.strip().split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip()
            
            # 处理数组
            if value.startswith('[') and value.endswith(']'):
                value = [v.strip().strip('"').strip("'") 
                        for v in value[1:-1].split(',') if v.strip()]
            # 处理字符串
            else:
                value = value.strip('"').strip("'")
            
            metadata[key] = value
    
    return metadata


def extract_content(content: str) -> str:
    """提取 Markdown 正文（去除前置元数据）"""
    pattern = r'^---\s*\n.*?\n---\s*\n'
    return re.sub(pattern, '', content, flags=re.DOTALL, count=1).strip()


def scan_knowledge_files() -> List[Dict[str, Any]]:
    """扫描所有知识文档"""
    documents = []
    
    for md_file in KNOWLEDGE_DIR.rglob("*.md"):
        # 跳过模板文件
        if md_file.name == "template.md":
            continue
            
        try:
            content = md_file.read_text(encoding='utf-8')
            metadata = parse_frontmatter(content)
            
            if not metadata.get('id'):
                continue
            
            doc = {
                "id": metadata.get('id'),
                "title": metadata.get('title', md_file.stem),
                "category": metadata.get('category', ''),
                "tags": metadata.get('tags', []),
                "difficulty": metadata.get('difficulty', 'intermediate'),
                "created": metadata.get('created', ''),
                "updated": metadata.get('updated', ''),
                "related": metadata.get('related', []),
                "path": str(md_file.relative_to(KNOWLEDGE_DIR.parent)),
                "content": extract_content(content),
                "file_size": len(content),
            }
            documents.append(doc)
            
        except Exception as e:
            print(f"Error processing {md_file}: {e}")
    
    return documents


def build_index(documents: List[Dict[str, Any]]) -> Dict[str, Any]:
    """构建索引"""
    index = {
        "version": "1.0.0",
        "generated_at": datetime.now().isoformat(),
        "total_documents": len(documents),
        "categories": {},
        "tags": {},
        "documents": {},
    }
    
    for doc in documents:
        doc_id = doc["id"]
        
        # 存储文档（不含完整内容，减少索引体积）
        index["documents"][doc_id] = {
            "id": doc_id,
            "title": doc["title"],
            "category": doc["category"],
            "tags": doc["tags"],
            "difficulty": doc["difficulty"],
            "path": doc["path"],
            "created": doc["created"],
            "updated": doc["updated"],
            "related": doc["related"],
            "file_size": doc["file_size"],
            # 存储内容摘要（前500字符）
            "summary": doc["content"][:500] + "..." if len(doc["content"]) > 500 else doc["content"],
        }
        
        # 分类统计
        category = doc["category"]
        if category:
            if category not in index["categories"]:
                index["categories"][category] = []
            index["categories"][category].append(doc_id)
        
        # 标签统计
        for tag in doc["tags"]:
            if tag not in index["tags"]:
                index["tags"][tag] = []
            index["tags"][tag].append(doc_id)
    
    return index


def save_documents(documents: List[Dict[str, Any]]):
    """保存完整文档供 RAG 使用"""
    docs_dir = RAG_DIR / "documents"
    docs_dir.mkdir(parents=True, exist_ok=True)
    
    for doc in documents:
        doc_file = docs_dir / f"{doc['id']}.json"
        with open(doc_file, 'w', encoding='utf-8') as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)


def main():
    """主函数"""
    print("[SCAN] 扫描知识库文档...")
    documents = scan_knowledge_files()
    print(f"[OK] 找到 {len(documents)} 个文档")
    
    print("\n[BUILD] 构建索引...")
    index = build_index(documents)
    
    # 确保目录存在
    RAG_DIR.mkdir(parents=True, exist_ok=True)
    
    # 保存索引
    with open(INDEX_FILE, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
    
    print(f"[OK] 索引已保存: {INDEX_FILE}")
    
    # 保存完整文档
    print("\n[SAVE] 保存文档...")
    save_documents(documents)
    print(f"[OK] 文档已保存到: {RAG_DIR / 'documents'}")
    
    # 打印统计
    print("\n[STATS] 统计信息:")
    print(f"  - 总文档数: {index['total_documents']}")
    print(f"  - 分类数: {len(index['categories'])}")
    print(f"  - 标签数: {len(index['tags'])}")
    print("\n[CATEGORIES] 分类:")
    for cat, docs in sorted(index['categories'].items()):
        print(f"  - {cat}: {len(docs)} 篇")
    print("\n[TAGS] 热门标签:")
    top_tags = sorted(index['tags'].items(), key=lambda x: len(x[1]), reverse=True)[:10]
    for tag, docs in top_tags:
        print(f"  - {tag}: {len(docs)} 篇")
    
    print("\n[DONE] 索引构建完成!")
    print(f"\n[TIP] 运行 'python scripts/search.py \"你的问题\"' 进行检索")


if __name__ == "__main__":
    main()
