"""Pytest configuration and fixtures."""

import pytest
from pathlib import Path


@pytest.fixture
def data_dir():
    """Return path to test data directory."""
    return Path(__file__).parent / "fixtures"


@pytest.fixture
def sample_candidate():
    """Sample candidate profile for testing."""
    return {
        "candidate_id": "test_001",
        "profile": {
            "headline": "Senior ML Engineer",
            "summary": "10 years building ML systems with expertise in semantic search and embeddings",
            "current_title": "Staff ML Engineer",
            "current_industry": "Technology",
            "years_of_experience": 10
        },
        "career_history": [
            {
                "company": "TechCorp",
                "title": "Staff ML Engineer",
                "industry": "Technology",
                "description": "Led retrieval team building FAISS-based semantic search serving 1M QPS in production. Designed NDCG-based evaluation framework. Owned end-to-end system.",
                "start_date": "2022-01-01",
                "end_date": "2024-06-01"
            },
            {
                "company": "DataCo",
                "title": "Senior ML Engineer",
                "industry": "Technology",
                "description": "Built ranking pipeline using LightGBM. Implemented A/B testing framework for search relevance.",
                "start_date": "2019-06-01",
                "end_date": "2022-01-01"
            }
        ],
        "skills": [
            {"name": "Python", "endorsements": 100},
            {"name": "Machine Learning", "endorsements": 95},
            {"name": "Semantic Search", "endorsements": 85},
            {"name": "Embeddings", "endorsements": 80},
            {"name": "FAISS", "endorsements": 70},
            {"name": "LightGBM", "endorsements": 65},
            {"name": "Production ML", "endorsements": 80}
        ]
    }


@pytest.fixture
def sample_jd_text():
    """Sample job description for testing."""
    return """
    Senior AI Engineer - Search & Ranking
    
    We're building the next generation of search and ranking systems.
    
    About the role:
    - Design and build semantic search infrastructure using embeddings
    - Develop ranking algorithms to order candidates/products
    - Create evaluation frameworks for search quality (NDCG, MRR, MAP)
    - Deploy production ML systems at scale
    - Work cross-functionally with product and data teams
    
    About you:
    - 5+ years ML/software engineering experience
    - Deep expertise in information retrieval, semantic search, or embeddings
    - Experience building production ML systems
    - Familiar with ranking, recommendation, or matching problems
    - Strong software engineering fundamentals
    
    Nice to have:
    - Learning-to-rank experience
    - Open source contributions
    - Public speaking or writing
    """


@pytest.fixture
def sample_features():
    """Sample extracted features for testing."""
    return {
        "search_retrieval": 0.85,
        "ranking_matching": 0.72,
        "production_readiness": 0.90,
        "evaluation_maturity": 0.65,
        "execution_ownership": 0.80,
        "authenticity": 0.88,
        "availability": 0.75,
        "consulting_only": False,
        "limited_ownership": False,
        "jd_match": 0.88
    }


def pytest_configure(config):
    """Configure pytest."""
    config.addinivalue_line(
        "markers", "slow: marks tests as slow"
    )
    config.addinivalue_line(
        "markers", "integration: marks tests as integration tests"
    )
