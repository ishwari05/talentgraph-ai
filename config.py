"""
Configuration settings for TalentGraph AI Candidate Ranking Engine.

This module contains:
- Path configurations for data, models, and outputs
- Domain-specific keyword lists for candidate evaluation
- Company type classifications
- Fuzzy ranking weights and thresholds
"""

from pathlib import Path

# ============================================================================
# PATH CONFIGURATION
# ============================================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
JD_DIR = DATA_DIR / "jd"
DEFAULT_JD = JD_DIR / "redrob_ai_engineer.txt"
OUTPUT_DIR = BASE_DIR / "outputs"

# ============================================================================
# DOMAIN-SPECIFIC KEYWORDS
# ============================================================================

MUST_HAVE_TERMS = [
    "embedding", "embeddings", "semantic search",
    "retrieval", "information retrieval", "vector search",
    "ranking", "ranker", "recommendation", "recommender",
    "matching", "search", "hybrid search",
    "faiss", "milvus", "pinecone", "weaviate", "qdrant",
    "elasticsearch", "opensearch",
    "llm", "large language model", "fine-tuning", "lora",
    "sentence-transformers", "bge", "e5",
    "production ml", "ml system", "deployed", "deployment",
    "a/b testing", "evaluation", "ndcg", "mrr", "map"
]

GOOD_COMPANY_TYPES = [
    "product", "saas", "marketplace", "ai", "ml", "hr-tech",
    "fintech", "e-commerce", "consumer internet"
]

BAD_FIT_TERMS = [
    "pure research", "academic lab", "research intern",
    "computer vision", "speech recognition", "robotics",
    "marketing manager", "sales manager"
]

CONSULTING_COMPANIES = [
    "tcs", "infosys", "wipro", "accenture", "cognizant",
    "capgemini", "mindtree", "ltimindtree", "hcl", "tech mahindra"
]
