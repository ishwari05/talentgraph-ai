from src.load_data import load_candidates
from src.jd_similarity import compute_jd_similarity
from config import DEFAULT_JD
from src.read_jd import load_jd

PATH = "data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

jd_text = load_jd(DEFAULT_JD)

candidates = load_candidates(PATH, limit=100)

scores = compute_jd_similarity(candidates, jd_text)

for candidate, score in zip(candidates[:10], scores[:10]):
    print(candidate["candidate_id"], round(score, 4))