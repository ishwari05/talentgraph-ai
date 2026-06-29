from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from src.preprocess import build_candidate_text


def compute_jd_similarity(candidates, jd_text):
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

    candidate_texts = [
        build_candidate_text(candidate)
        for candidate in candidates
    ]

    print("Encoding JD...")
    jd_embedding = model.encode(
        [jd_text],
        normalize_embeddings=True
    )

    print("Encoding candidates for JD similarity...")
    candidate_embeddings = model.encode(
        candidate_texts,
        batch_size=64,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    scores = cosine_similarity(jd_embedding, candidate_embeddings)[0]

    return [float(score) for score in scores]