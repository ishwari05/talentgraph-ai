import os
import csv
import json
import argparse
from config import DEFAULT_JD
from src.read_jd import load_jd
from src.load_data import load_candidates
from src.features import extract_features
from src.semantic_features import compute_semantic_features
from src.combined_features import combine_features
from src.thresholds import compute_thresholds, get_dynamic_levels
from src.fuzzy_ranker import fuzzy_rank
from src.jd_similarity import compute_jd_similarity
from src.explainability import generate_explanation

PATH = "data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"

def main():
    parser = argparse.ArgumentParser(description="Candidate Ranking Engine")
    parser.add_argument(
        "--jd",
        type=str,
        default=str(DEFAULT_JD),
        help="Path to job description text file."
    )
    args = parser.parse_args()
    
    print(f"Loading job description from {args.jd}...")
    jd_text = load_jd(args.jd)
    
    print("Loading candidates...")
    candidates = load_candidates(PATH) # Load all candidates for submission
    
    print("Extracting rule features...")
    rule_features = [extract_features(c) for c in candidates]
    
    print("Extracting semantic features...")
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
    
    print("Ranking candidates...")
    results = []
    explanations = []
    
    for candidate, features in zip(candidates, combined_features):
        levels = get_dynamic_levels(features, thresholds)
        score, label, reasons, critical_score = fuzzy_rank(features, levels)
        
        # Add to results
        results.append({
            "candidate_id": candidate["candidate_id"],
            "score": score,
            "label": label
        })
        
        # Generate explainability payload
        explanation = generate_explanation(
            candidate["candidate_id"], 
            score, 
            label, 
            features, 
            levels, 
            critical_score
        )
        explanations.append(explanation)
        
    # Sort results by score descending
    results.sort(key=lambda x: x["score"], reverse=True)
    
    # Write ranked candidates to CSV
    output_csv = "ranked_candidates.csv"
    print(f"Writing {output_csv}...")
    with open(output_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["candidate_id", "score", "label"])
        for r in results:
            writer.writerow([r["candidate_id"], r["score"], r["label"]])
            
    # Write explanations to JSON
    os.makedirs("outputs", exist_ok=True)
    output_json = "outputs/candidate_explanations.json"
    print(f"Writing {output_json}...")
    with open(output_json, "w") as f:
        json.dump(explanations, f, indent=2)
        
    print("Done! Submission files generated.")

if __name__ == "__main__":
    main()
