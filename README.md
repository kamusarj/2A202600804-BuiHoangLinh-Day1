# 2A202600804-Track3-Day4

**AICB-P2T3 · Ngày 19 · GraphRAG with Neo4j**  
**Học viên:** Bùi Hoàng Linh · **MSSV:** 2A202600804

---

## Tổng quan

Graph-based Retrieval-Augmented Generation (GraphRAG) sử dụng Neo4j graph database kết hợp với LLM để trả lời câu hỏi thông qua Cypher queries.

## Kiến trúc

```
Câu hỏi tự nhiên → LLM sinh Cypher → Neo4j Graph → Kết quả
```

## Prerequisites

| Dependency | Bắt buộc? | Dùng cho |
|-----------|-----------|----------|
| Neo4j (local hoặc AuraDB) | ✅ Có | Graph database |
| Python 3.11+ | ✅ Có | Runtime |
| `LLM_API_KEY` | ✅ Có | Sinh Cypher queries |

## Quick Start

```bash
git clone <repo-url> && cd 2A202600804-BuiHoangLinh-Day19
pip install -r requirements.txt
cp .env.example .env          # Điền Neo4j + API keys
python graphrag_neo4j.py
```

## Cấu trúc repo

```
2A202600804-BuiHoangLinh-Day19/
├── README.md            # File này
├── config.py            # Shared configuration
├── graphrag_neo4j.py    # ★ Main script — GraphRAG pipeline
├── requirements.txt     # Dependencies
├── .env.example         # API keys template
└── .gitignore
```

## Flow xử lý

1. Kết nối Neo4j graph database
2. Load schema từ graph
3. Prompt LLM sinh Cypher query từ câu hỏi tự nhiên
4. Thực thi Cypher query trên Neo4j
5. Trả về kết quả truy vấn
