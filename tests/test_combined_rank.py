from src.load_data import load_candidates
from src.features import extract_features
from config import DEFAULT_JD
from src.read_jd import load_jd
from src.semantic_features import compute_semantic_features
from src.combined_features import combine_features
from src.thresholds import compute_thresholds, get_dynamic_levels
from src.fuzzy_ranker import fuzzy_rank
from src.jd_similarity import compute_jd_similarity

PATH = "data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

jd_text = load_jd(DEFAULT_JD)

candidates = load_candidates(PATH, limit=1000)

print("Extracting rule features...")
rule_features = [extract_features(c) for c in candidates]

print("Extracting semantic dimension features...")
semantic_features = compute_semantic_features(candidates)

print("Computing JD similarity...")
jd_scores = compute_jd_similarity(candidates, jd_text)

print("Combining features...")
combined_features = []

for rule_row, semantic_row, jd_score in zip(rule_features, semantic_features, jd_scores):
    combined = combine_features(rule_row, semantic_row)
    combined["jd_match"] = jd_score
    combined_features.append(combined)

print("Computing dynamic thresholds...")
thresholds = compute_thresholds(combined_features)

results = []

for candidate, features in zip(candidates, combined_features):
    levels = get_dynamic_levels(features, thresholds)
    score, label, reasons, critical_score = fuzzy_rank(features, levels)

    results.append({
        "candidate_id": candidate["candidate_id"],
        "score": score,
        "label": label,
        "reasons": reasons,
    })

results.sort(key=lambda x: x["score"], reverse=True)

print("\nTOP 20 CANDIDATES\n")

for r in results[:20]:
    print(r["candidate_id"], r["score"], r["label"], r["reasons"][0])