def generate_explanation(candidate_id, final_score, label, features, levels, critical_score):
    """
    Generate an explainability JSON payload for the recruiter dashboard.
    """
    positive_signals = []
    
    if levels.get("search_retrieval") == "high":
        positive_signals.append("Strong retrieval experience")
    if levels.get("production_readiness") == "high":
        positive_signals.append("Production deployment evidence")
    if levels.get("ranking_matching") in ["medium", "high"]:
        positive_signals.append("Ranking/recommendation systems")
    
    # We can check jd_match either via levels or the float feature directly
    if levels.get("jd_match") == "high" or features.get("jd_match", 0) > 0.7:
        positive_signals.append("High JD similarity")
        
    if levels.get("availability") == "high":
        positive_signals.append("High recruiter engagement")
    if levels.get("execution_ownership") == "high":
        positive_signals.append("Strong ownership")

    negative_signals = []
    
    if features.get("consulting_only"):
        negative_signals.append("Consulting-only background")
    if features.get("limited_ownership"):
        negative_signals.append("Limited ownership")
    if levels.get("search_retrieval") == "low":
        negative_signals.append("Weak retrieval evidence")
    if levels.get("authenticity") == "low":
        negative_signals.append("Low authenticity")
        
    # Either the rule flag is active or derived dynamic level is low
    if features.get("inactive_or_unresponsive") or levels.get("availability") == "low":
        negative_signals.append("Poor recruiter responsiveness")

    return {
        "candidate_id": candidate_id,
        "final_score": final_score,
        "label": label,
        "positive_signals": positive_signals,
        "negative_signals": negative_signals,
        "critical_score": round(critical_score, 2)
    }
