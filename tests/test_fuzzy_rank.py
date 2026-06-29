from src.load_data import load_candidates
from src.features import extract_features
from src.thresholds import compute_thresholds, get_dynamic_levels
from src.fuzzy_ranker import fuzzy_rank

path = "/Users/ishwaripandit05/Documents/projects/talentgraph-ai/data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

candidates = load_candidates(path, limit=1000)

feature_rows = [extract_features(c) for c in candidates]
thresholds = compute_thresholds(feature_rows)

print("=== TOP 10 SAMPLE FUZZY RESULTS ===")

for candidate, features in zip(candidates[:10], feature_rows[:10]):
    levels = get_dynamic_levels(features, thresholds)
    score, label, reasons, critical_score = fuzzy_rank(features, levels)

    print(candidate["candidate_id"])
    print("Score:", score)
    print("Label:", label)
    print("Levels:", levels)
    print("Reasons:", reasons)
    print()