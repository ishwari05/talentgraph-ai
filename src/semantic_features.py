from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


REFERENCE_TEXTS = {
    "semantic_search_retrieval": """
    Built semantic search, vector retrieval, embedding-based matching,
    candidate search, hybrid search, nearest neighbor retrieval,
    recommendation search, retrieval infrastructure.
    """,

    "ranking_matching": """
    Built ranking systems, search relevance, candidate-job matching,
    recommendation ranking, learning-to-rank, scoring pipelines,
    recommender systems, marketplace matching.
    """,

    "production_ml": """
    Deployed machine learning systems to production, served real users,
    handled monitoring, latency, model inference, pipelines, scale,
    reliability, production data workflows.
    """,

    "evaluation": """
    Designed evaluation frameworks for ranking and retrieval systems,
    NDCG, MRR, MAP, offline benchmarks, A/B testing,
    quality regression, user feedback loops.
    """,

    "ownership": """
    Owned systems end-to-end, led architecture, shipped products,
    built from scratch, launched features, worked cross-functionally,
    mentored engineers, took product ownership.
    """
}


def build_career_text(candidate):
    profile = candidate.get("profile", {})
    career = candidate.get("career_history", [])

    parts = [
        profile.get("headline", ""),
        profile.get("summary", ""),
        profile.get("current_title", ""),
        profile.get("current_industry", ""),
    ]

    for job in career:
        parts.append(job.get("title", ""))
        parts.append(job.get("industry", ""))
        parts.append(job.get("description", ""))

    return " ".join(parts)


def compute_semantic_features(candidates):
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

    candidate_texts = [build_career_text(c) for c in candidates]
    reference_keys = list(REFERENCE_TEXTS.keys())
    reference_texts = [REFERENCE_TEXTS[k] for k in reference_keys]

    print("Encoding candidate career texts...")
    candidate_embeddings = model.encode(
        candidate_texts,
        batch_size=64,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    print("Encoding reference role dimensions...")
    reference_embeddings = model.encode(
        reference_texts,
        normalize_embeddings=True
    )

    similarities = cosine_similarity(candidate_embeddings, reference_embeddings)

    semantic_rows = []

    for row in similarities:
        semantic_rows.append({
            key: float(value)
            for key, value in zip(reference_keys, row)
        })

    return semantic_rows