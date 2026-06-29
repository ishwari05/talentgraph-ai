import os
import csv
import json
import math
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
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



def generate_mock_gold_labels(candidates_path, output_path):
    print("Generating mock gold_labels.csv for testing...")
    candidates = load_candidates(candidates_path, limit=200)
    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["candidate_id", "label"])
        # Mock logic: assigning semi-random labels
        for i, c in enumerate(candidates):
            lbl = 2 if i % 10 == 0 else (1 if i % 5 == 0 else 0)
            writer.writerow([c["candidate_id"], lbl])

def load_gold_labels(path):
    labels = {}
    with open(path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            labels[row["candidate_id"]] = int(row["label"])
    return labels

def extract_candidate_text(candidate):
    text_parts = []
    profile = candidate.get("profile", {})
    if profile.get("summary"):
        text_parts.append(profile["summary"])
    for exp in candidate.get("career_history", []):
        if exp.get("description"):
            text_parts.append(exp["description"])
    return " ".join(text_parts)

def evaluate_baseline(candidates, jd_text):
    print("Running baseline keyword search...")
    corpus = [extract_candidate_text(c) for c in candidates]
    corpus.append(jd_text)
    
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    candidate_vectors = tfidf_matrix[:-1]
    jd_vector = tfidf_matrix[-1]
    
    similarities = cosine_similarity(candidate_vectors, jd_vector).flatten()
    
    results = []
    for c, sim in zip(candidates, similarities):
        results.append({
            "candidate_id": c["candidate_id"],
            "score": sim
        })
        
    results.sort(key=lambda x: x["score"], reverse=True)
    return results

def evaluate_hybrid(candidates, jd_text):
    print("Running hybrid ranking pipeline...")
    rule_features = [extract_features(c) for c in candidates]
    semantic_features = compute_semantic_features(candidates)
    jd_scores = compute_jd_similarity(candidates, jd_text)
    
    combined_features = []
    for rule_row, semantic_row, jd_score in zip(rule_features, semantic_features, jd_scores):
        combined = combine_features(rule_row, semantic_row)
        combined["jd_match"] = jd_score
        combined_features.append(combined)
        
    thresholds = compute_thresholds(combined_features)
    
    results = []
    for candidate, features in zip(candidates, combined_features):
        levels = get_dynamic_levels(features, thresholds)
        score, label, reasons, critical_score = fuzzy_rank(features, levels)
        
        results.append({
            "candidate_id": candidate["candidate_id"],
            "score": score
        })
        
    results.sort(key=lambda x: x["score"], reverse=True)
    return results

def compute_ndcg_at_k(ranked_labels, k=10):
    dcg = 0
    for i in range(min(k, len(ranked_labels))):
        rel = ranked_labels[i]
        dcg += (2**rel - 1) / math.log2(i + 2)
        
    ideal_labels = sorted(ranked_labels, reverse=True)
    idcg = 0
    for i in range(min(k, len(ideal_labels))):
        rel = ideal_labels[i]
        idcg += (2**rel - 1) / math.log2(i + 2)
        
    if idcg == 0:
        return 0.0
    return dcg / idcg

def compute_mrr(ranked_labels):
    for i, rel in enumerate(ranked_labels):
        if rel >= 1: # Consider both good (2) and maybe (1) as relevant for MRR
            return 1.0 / (i + 1)
    return 0.0

def compute_precision_at_k(ranked_labels, k=10):
    relevant_count = 0
    for i in range(min(k, len(ranked_labels))):
        if ranked_labels[i] >= 1:
            relevant_count += 1
    return relevant_count / min(k, len(ranked_labels))

def run_evaluation(jd_text):
    data_path = "data/[PUB] India_runs_data_and_ai_challenge/India_runs_data_and_ai_challenge/candidates.jsonl"
    gold_labels_path = "gold_labels.csv"
    
    if not os.path.exists(gold_labels_path):
        generate_mock_gold_labels(data_path, gold_labels_path)
        
    gold_labels = load_gold_labels(gold_labels_path)
    
    # Load only candidates that we have labels for
    all_candidates = load_candidates(data_path)
    candidates = [c for c in all_candidates if c["candidate_id"] in gold_labels]
    
    print(f"Loaded {len(candidates)} candidates for evaluation.")
    
    baseline_results = evaluate_baseline(candidates, jd_text)
    hybrid_results = evaluate_hybrid(candidates, jd_text)
    
    # Extract labels for the ranked lists
    baseline_ranked_labels = [gold_labels[r["candidate_id"]] for r in baseline_results]
    hybrid_ranked_labels = [gold_labels[r["candidate_id"]] for r in hybrid_results]
    
    # Compute metrics
    b_ndcg = compute_ndcg_at_k(baseline_ranked_labels, 10)
    b_mrr = compute_mrr(baseline_ranked_labels)
    b_p10 = compute_precision_at_k(baseline_ranked_labels, 10)
    
    h_ndcg = compute_ndcg_at_k(hybrid_ranked_labels, 10)
    h_mrr = compute_mrr(hybrid_ranked_labels)
    h_p10 = compute_precision_at_k(hybrid_ranked_labels, 10)
    
    print("\n=== Evaluation ===\n")
    print("Baseline:")
    print(f"NDCG@10 = {b_ndcg:.4f}")
    print(f"MRR = {b_mrr:.4f}")
    print(f"Precision@10 = {b_p10:.4f}\n")
    print("Hybrid:")
    print(f"NDCG@10 = {h_ndcg:.4f}")
    print(f"MRR = {h_mrr:.4f}")
    print(f"Precision@10 = {h_p10:.4f}\n")
    print("Improvement:")
    print(f"NDCG Improvement = {h_ndcg - b_ndcg:+.4f}")
    print(f"MRR Improvement = {h_mrr - b_mrr:+.4f}")
    print(f"Precision Improvement = {h_p10 - b_p10:+.4f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Candidate Ranking Evaluation")
    parser.add_argument(
        "--jd",
        type=str,
        default=str(DEFAULT_JD),
        help="Path to job description text file."
    )
    args = parser.parse_args()
    
    print(f"Loading job description from {args.jd}...")
    jd_text = load_jd(args.jd)
    
    run_evaluation(jd_text)
