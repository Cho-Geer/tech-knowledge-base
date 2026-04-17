#!/usr/bin/env python3
"""
知识库搜索脚本
支持关键词搜索和语义搜索（需配置嵌入模型）
"""

import os
import sys
import json
import re
from pathlib import Path
from typing import List, Dict, Any, Optional
from difflib import SequenceMatcher

# 配置
RAG_DIR = Path(__file__).parent.parent / ".rag"
INDEX_FILE = RAG_DIR / "index.json"
DOCS_DIR = RAG_DIR / "documents"


def load_index() -> Optional[Dict[str, Any]]:
    """加载索引"""
    if not INDEX_FILE.exists():
        print("❌ 索引不存在，请先运行: python scripts/build_index.py")
        return None
    
    with open(INDEX_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def load_document(doc_id: str) -> Optional[Dict[str, Any]]:
    """加载完整文档"""
    doc_file = DOCS_DIR / f"{doc_id}.json"
    if not doc_file.exists():
        return None
    
    with open(doc_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def keyword_search(query: str, index: Dict[str, Any], top_k: int = 5) -> List[Dict[str, Any]]:
    """关键词搜索"""
    query_lower = query.lower()
    query_words = set(query_lower.split())
    
    results = []
    
    for doc_id, doc in index["documents"].items():
        score = 0
        
        # 标题匹配（权重高）
        title_lower = doc["title"].lower()
        if query_lower in title_lower:
            score += 10
        if any(word in title_lower for word in query_words):
            score += 5
        
        # 标签匹配
        for tag in doc["tags"]:
            if any(word in tag.lower() for word in query_words):
                score += 3
        
        # 分类匹配
        if query_lower in doc["category"].lower():
            score += 2
        
        # 摘要匹配
        summary_lower = doc.get("summary", "").lower()
        if query_lower in summary_lower:
            score += 2
        if any(word in summary_lower for word in query_words):
            score += 1
        
        if score > 0:
            results.append({
                "id": doc_id,
                "score": score,
                "document": doc,
            })
    
    # 按分数排序
    results.sort(key=lambda x: x["score"], reverse=True)
    return results[:top_k]


def category_search(category: str, index: Dict[str, Any]) -> List[Dict[str, Any]]:
    """按分类搜索"""
    doc_ids = index["categories"].get(category, [])
    results = []
    
    for doc_id in doc_ids:
        doc = index["documents"].get(doc_id)
        if doc:
            results.append({
                "id": doc_id,
                "score": 1,
                "document": doc,
            })
    
    return results


def tag_search(tag: str, index: Dict[str, Any]) -> List[Dict[str, Any]]:
    """按标签搜索"""
    doc_ids = index["tags"].get(tag, [])
    results = []
    
    for doc_id in doc_ids:
        doc = index["documents"].get(doc_id)
        if doc:
            results.append({
                "id": doc_id,
                "score": 1,
                "document": doc,
            })
    
    return results


def format_result(result: Dict[str, Any], show_content: bool = False) -> str:
    """格式化搜索结果"""
    doc = result["document"]
    
    output = []
    output.append(f"\n{'='*60}")
    output.append(f"[DOC] {doc['title']}")
    output.append(f"   ID: {doc['id']}")
    output.append(f"   分类: {doc['category']}")
    output.append(f"   标签: {', '.join(doc['tags'])}")
    output.append(f"   相关度: {result['score']}")
    output.append(f"   路径: {doc['path']}")
    
    if show_content and "summary" in doc:
        output.append(f"\n[SUMMARY] 摘要:")
        output.append(f"   {doc['summary'][:300]}...")
    
    return "\n".join(output)


def print_help():
    """打印帮助信息"""
    help_text = """
🔍 知识库搜索工具

使用方法:
  python search.py "关键词"              # 关键词搜索
  python search.py --category backend   # 按分类搜索
  python search.py --tag nestjs         # 按标签搜索
  python search.py --list-categories    # 列出所有分类
  python search.py --list-tags          # 列出所有标签
  python search.py --help               # 显示帮助

示例:
  python search.py "NestJS 异常处理"
  python search.py "RAG 嵌入模型"
  python search.py --category ai/rag
  python search.py --tag error-handling
"""
    print(help_text)


def main():
    """主函数"""
    args = sys.argv[1:]
    
    if not args or args[0] in ['--help', '-h']:
        print_help()
        return
    
    # 加载索引
    index = load_index()
    if not index:
        return
    
    # 列出分类
    if args[0] == '--list-categories':
        print("[CATEGORIES] 所有分类:")
        for cat in sorted(index["categories"].keys()):
            count = len(index["categories"][cat])
            print(f"  - {cat} ({count} 篇)")
        return
    
    # 列出标签
    if args[0] == '--list-tags':
        print("[TAGS] 所有标签:")
        for tag in sorted(index["tags"].keys()):
            count = len(index["tags"][tag])
            print(f"  - {tag} ({count} 篇)")
        return
    
    # 分类搜索
    if args[0] == '--category':
        if len(args) < 2:
            print("[ERROR] 请提供分类名称")
            return
        category = args[1]
        results = category_search(category, index)
        print(f"[CATEGORY] 分类 '{category}' 的文档 ({len(results)} 篇):")
    
    # 标签搜索
    elif args[0] == '--tag':
        if len(args) < 2:
            print("[ERROR] 请提供标签名称")
            return
        tag = args[1]
        results = tag_search(tag, index)
        print(f"[TAG] 标签 '{tag}' 的文档 ({len(results)} 篇):")
    
    # 关键词搜索
    else:
        query = ' '.join(args)
        results = keyword_search(query, index)
        print(f"[SEARCH] 搜索 '{query}' 的结果 ({len(results)} 篇):")
    
    # 显示结果
    if not results:
        print("  未找到相关文档")
        return
    
    for i, result in enumerate(results, 1):
        print(format_result(result, show_content=True))
        
        # 加载并显示完整内容（可选）
        if i <= 3:  # 只显示前3篇的完整内容提示
            full_doc = load_document(result["id"])
            if full_doc:
                content_preview = full_doc["content"][:500]
                print(f"\n[PREVIEW] 内容预览:")
                print(f"   {content_preview}...")
    
    print(f"\n{'='*60}")
    print(f"[OK] 共找到 {len(results)} 个结果")
    print(f"\n[TIP] 使用 'python search.py \"更具体的关键词\"' 获得更精确的结果")


if __name__ == "__main__":
    main()
