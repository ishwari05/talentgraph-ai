from src.load_data import load_candidates
from src.semantic_features import compute_semantic_features

path = "data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

candidates = load_candidates(path, limit=100)

semantic_rows = compute_semantic_features(candidates)

for candidate, row in zip(candidates[:5], semantic_rows[:5]):
    print(candidate["candidate_id"])
    print(row)
    print()