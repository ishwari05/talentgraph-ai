JD_WEIGHTS = {
    "jd_match": 0.35,
    "role_relevance": 0.20,
    "search_retrieval": 0.15,
    "ranking_matching": 0.13,
    "production_readiness": 0.15,
    "evaluation_maturity": 0.08,
    "execution_ownership": 0.06,
    "authenticity": 0.05,
    "availability": 0.03,
}


def base_score(features):
    return sum(features.get(feature, 0) * weight for feature, weight in JD_WEIGHTS.items()) * 100


def get_label(score):
    if score >= 85:
        return "excellent"
    if score >= 70:
        return "strong"
    if score >= 55:
        return "possible"
    if score >= 35:
        return "weak"
    return "reject"


def fuzzy_rank(features, levels):
    reasons = []
    score = base_score(features)

    critical_score = (
        features.get("search_retrieval", 0) +
        features.get("ranking_matching", 0) +
        features.get("production_readiness", 0)
    ) / 3

    if critical_score < 0.25:
        score -= 25
        reasons.append("Missing core retrieval/ranking/production capabilities.")
    elif critical_score < 0.40:
        score -= 15
        reasons.append("Partial evidence for retrieval/ranking/production capabilities.")

    if (
        levels["search_retrieval"] == "high"
        and levels["production_readiness"] == "high"
        and levels["authenticity"] in ["medium", "high"]
    ):
        score += 6
        reasons.append("High retrieval/search plus production evidence.")

    if (
        levels["ranking_matching"] in ["medium", "high"]
        and levels["production_readiness"] == "high"
        and levels["evaluation_maturity"] in ["medium", "high"]
    ):
        score += 5
        reasons.append("Ranking/matching, production, and evaluation evidence align well.")

    if (
        levels["production_readiness"] == "high"
        and levels["execution_ownership"] == "high"
        and levels["authenticity"] in ["medium", "high"]
    ):
        score += 4
        reasons.append("Strong production ownership and authentic career evidence.")

    if levels["role_relevance"] == "low":
        score -= 12
        reasons.append("Low role relevance: career titles do not align with senior AI engineering.")

    if features.get("consulting_only"):
        score -= 12
        reasons.append("Consulting-only career path is a stated JD risk.")
    elif features.get("current_consulting"):
        score -= 5
        reasons.append("Currently employed at a consulting/services company.")

    if features.get("keyword_stuffer"):
        score -= 15
        reasons.append("AI keyword claims are not sufficiently supported by career history.")

    if features.get("research_only"):
        score -= 12
        reasons.append("Research-heavy profile without production deployment evidence.")

    if features.get("inactive_or_unresponsive"):
        score -= 8
        reasons.append("Low recruiter responsiveness or availability.")

    if features.get("limited_ownership"):
        score -= 8
        reasons.append("Limited senior ownership or partial production responsibility.")

    if levels["availability"] == "low":
        score -= 3
        reasons.append("Weak recruiter engagement and availability signals.")

    if levels["authenticity"] == "low":
        score -= 6
        reasons.append("Low authenticity between claimed and demonstrated skills.")

    score = max(0, min(score, 100))
    label = get_label(score)

    if not reasons:
        reasons.append("Score based on JD-aligned semantic and fuzzy feature strengths.")

    return round(score, 2), label, reasons, round(critical_score, 4)