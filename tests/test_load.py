from src.load_data import load_candidates
from src.preprocess import build_candidate_text

path = "/Users/ishwaripandit05/Documents/projects/talentgraph-ai/data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"
candidates = load_candidates(path, limit=3)

print("Loaded:", len(candidates))
print()
print(build_candidate_text(candidates[0])[:1000])