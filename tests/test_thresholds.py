from src.load_data import load_candidates
from src.features import extract_features
from src.thresholds import compute_thresholds, get_dynamic_levels

path = "/Users/ishwaripandit05/Documents/projects/talentgraph-ai/data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

candidates = load_candidates(path, limit=1000)

feature_rows = [extract_features(c) for c in candidates]

thresholds = compute_thresholds(feature_rows)

print("=== THRESHOLDS ===")
for k, v in thresholds.items():
    print(k, v)

print("\n=== SAMPLE LEVELS ===")
for candidate, features in zip(candidates[:3], feature_rows[:3]):
    print(candidate["candidate_id"])
    print(get_dynamic_levels(features, thresholds))
    print()