from src.load_data import load_candidates
from src.features import extract_features

path = "/Users/ishwaripandit05/Documents/projects/talentgraph-ai/data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

candidates = load_candidates(path, limit=3)

for candidate in candidates:
    print(candidate["candidate_id"])
    print(extract_features(candidate))
    print()