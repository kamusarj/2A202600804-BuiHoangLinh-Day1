#!/usr/bin/env python3
"""
Lab 19: GraphRAG with Neo4j — Main Entry Point
================================================
Graph-based Retrieval-Augmented Generation using Neo4j + LLM.
Sinh Cypher queries từ câu hỏi tự nhiên và truy vấn đồ thị tri thức.

Usage:
    python graphrag_neo4j.py
"""

import time
from config import (
    NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD,
    LLM_API_KEY, LLM_BASE_URL, LLM_MODEL,
    CYPHER_MAX_TOKENS, CYPHER_TEMPERATURE,
)
from openai import OpenAI
from langchain_community.graphs import Neo4jGraph
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


# --- Kết nối Neo4j ---
def get_graph() -> Neo4jGraph:
    """Khởi tạo kết nối Neo4j graph."""
    return Neo4jGraph(
        url=NEO4J_URI,
        username=NEO4J_USERNAME,
        password=NEO4J_PASSWORD,
    )


# --- Khởi tạo LLM ---
def get_llm_client() -> OpenAI:
    """Khởi tạo OpenAI-compatible client."""
    return OpenAI(
        api_key=LLM_API_KEY,
        base_url=LLM_BASE_URL,
    )


# --- Call LLM ---
def call_llm(prompt: str, client: OpenAI) -> str:
    """Gọi LLM API để sinh văn bản."""
    try:
        response = client.chat.completions.create(
            model=LLM_MODEL,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=CYPHER_MAX_TOKENS,
            temperature=CYPHER_TEMPERATURE,
        )
        return response.choices[0].message.content or ""
    except Exception as e:
        return f"Lỗi khi gọi LLM: {e}"


# --- Prompt template ---
CYPHER_GENERATION_TEMPLATE = """
Based on the Neo4j graph schema below, write a Cypher query that would answer the user's question.
Return ONLY the Cypher query, no additional text.

Schema: {schema}

Question: {question}
Cypher query:
"""

cypher_prompt = PromptTemplate.from_template(CYPHER_GENERATION_TEMPLATE)


# --- Build chain ---
def build_cypher_chain(graph: Neo4jGraph, client: OpenAI):
    """Xây dựng chain: question → Cypher query."""
    return (
        {
            "schema": lambda _: graph.get_schema,
            "question": RunnablePassthrough(),
        }
        | cypher_prompt
        | RunnablePassthrough().assign(
            response=lambda x: call_llm(x.text, client)
        )
        | StrOutputParser()
    )


# --- Query GraphRAG ---
def query_graphrag(question: str, graph: Neo4jGraph, chain) -> str:
    """Truy vấn đồ thị và trả lời câu hỏi."""
    try:
        # Sinh Cypher query từ câu hỏi tự nhiên
        cypher_query = chain.invoke(question)
        print(f"  Cypher: {cypher_query}")

        # Thực thi query trên Neo4j
        result = graph.query(cypher_query)
        return result
    except Exception as e:
        return f"Lỗi khi truy vấn: {e}"


def main():
    print("=" * 60)
    print("LAB 19: GRAPHRAG WITH NEO4J")
    print("=" * 60)
    start = time.time()

    print("\n📌 Kết nối Neo4j...")
    graph = get_graph()
    print(f"   Schema: {graph.get_schema}")

    print("\n📌 Khởi tạo LLM...")
    client = get_llm_client()

    print("\n📌 Xây dựng Cypher chain...")
    chain = build_cypher_chain(graph, client)

    # --- Các câu hỏi mẫu ---
    sample_questions = [
        "What are the key factors for electric vehicle market growth?",
        "Which companies are leading in AI research?",
        "What is the relationship between technology and innovation?",
    ]

    for q in sample_questions:
        print(f"\n🔍 Câu hỏi: {q}")
        answer = query_graphrag(q, graph, chain)
        print(f"📝 Trả lời: {answer}")

    elapsed = time.time() - start
    print(f"\n⏱️  Total time: {elapsed:.2f}s")
    print("✅ Done!")


if __name__ == "__main__":
    main()
