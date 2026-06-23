"""Shared configuration for Lab 19 — GraphRAG with Neo4j."""

import os
from dotenv import load_dotenv

load_dotenv()

# --- Neo4j ---
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "")

# --- LLM (OpenAI-compatible) ---
LLM_API_KEY = os.getenv("LLM_API_KEY", "")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")

# --- Cypher generation ---
CYPHER_MAX_TOKENS = int(os.getenv("CYPHER_MAX_TOKENS", "256"))
CYPHER_TEMPERATURE = float(os.getenv("CYPHER_TEMPERATURE", "0.3"))
