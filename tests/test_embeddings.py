from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

texts = [
    "Built production ML systems using embeddings and retrieval.",
    "Frontend developer using HTML CSS React.",
]

job_description = "Senior AI Engineer with experience in LLMs, embeddings, retrieval systems, and production ML."

jd_emb = model.encode([job_description], normalize_embeddings=True)
text_emb = model.encode(texts, normalize_embeddings=True)

scores = cosine_similarity(jd_emb, text_emb)[0]

for text, score in zip(texts, scores):
    print(round(score, 4), "=>", text)