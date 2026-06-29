def get_all_text(candidate):
    profile = candidate.get("profile", {})
    career = candidate.get("career_history", [])
    skills = candidate.get("skills", [])

    parts = [
        profile.get("headline", ""),
        profile.get("summary", ""),
        profile.get("current_title", ""),
        profile.get("current_industry", ""),
    ]

    for job in career:
        parts += [
            job.get("company", ""),
            job.get("title", ""),
            job.get("industry", ""),
            job.get("description", ""),
        ]

    for skill in skills:
        parts.append(skill.get("name", ""))

    return " ".join(parts).lower()


def count_evidence(text, evidence_groups):
    score = 0
    for phrase in evidence_groups.get("direct", []):
        if phrase in text:
            score += 3
    for phrase in evidence_groups.get("related", []):
        if phrase in text:
            score += 2
    for phrase in evidence_groups.get("tools", []):
        if phrase in text:
            score += 2
    return score


def normalize(value, max_value):
    return min(value / max_value, 1.0) if max_value else 0


SEARCH_RETRIEVAL_EVIDENCE = {
    "direct": ["retrieval", "semantic search", "vector search", "embeddings", "hybrid search"],
    "related": ["matching engine", "matching system", "dense vector", "nearest neighbor", "ann search", "candidate search", "search relevance", "recommendation engine", "recommender system"],
    "tools": ["faiss", "milvus", "pinecone", "weaviate", "qdrant", "elasticsearch", "opensearch", "sentence-transformers", "bge", "e5", "pgvector"],
}

RANKING_EVIDENCE = {
    "direct": ["ranking", "ranker", "learning to rank", "search ranking"],
    "related": ["recommendation", "recommender", "matching", "scoring model", "personalization", "ranking pipeline", "candidate ranking", "re-ranking"],
    "tools": ["xgboost", "lightgbm", "ltr", "ranknet", "lambdamart"],
}

PRODUCTION_EVIDENCE = {
    "direct": ["production", "deployed", "deployment", "real users", "live system", "productionized"],
    "related": ["scale", "scalable", "latency", "monitoring", "inference", "pipeline", "on-call", "uptime", "sla", "batch processing", "streaming", "data quality"],
    "tools": ["airflow", "kafka", "spark", "docker", "kubernetes", "aws", "gcp", "azure", "mlflow", "bentoml"],
}

EVALUATION_EVIDENCE = {
    "direct": ["ndcg", "mrr", "map", "a/b test", "ab test", "evaluation framework", "offline benchmark"],
    "related": ["feedback loop", "quality regression", "experiment", "ranking metrics", "model evaluation", "metrics"],
    "tools": ["wandb", "weights & biases", "mlflow"],
}

OWNERSHIP_EVIDENCE = {
    "direct": ["owned", "led", "designed", "architected", "launched", "shipped", "built from scratch"],
    "related": ["0 to 1", "founding", "first engineer", "mentored", "drove", "end-to-end", "cross-functional"],
    "tools": [],
}

AI_CLAIM_TERMS = [
    "llm", "rag", "embedding", "embeddings", "retrieval", "ranking",
    "vector", "fine-tuning", "machine learning", "ml", "recommendation",
    "nlp", "transformer"
]

CONSULTING_COMPANIES = [
    "tcs", "infosys", "wipro", "accenture", "cognizant",
    "capgemini", "mindtree", "ltimindtree", "hcl", "tech mahindra"
]

AI_ROLE_TERMS = [
    "ml engineer", "machine learning engineer", "ai engineer",
    "data scientist", "applied scientist", "research engineer",
    "nlp engineer", "search engineer", "relevance engineer",
    "recommendation engineer", "ml scientist", "ai researcher"
]

BAD_ROLE_TERMS = [
    "marketing manager", "content writer", "graphic designer",
    "business analyst", "sales manager", "customer support",
    "mechanical engineer", "seo"
]


def compute_role_relevance(candidate):
    profile = candidate.get("profile", {})
    career = candidate.get("career_history", [])

    titles = [
        profile.get("current_title", "").lower()
    ]

    for job in career:
        titles.append(job.get("title", "").lower())

    title_text = " ".join(titles)

    ai_hits = sum(1 for term in AI_ROLE_TERMS if term in title_text)
    bad_hits = sum(1 for term in BAD_ROLE_TERMS if term in title_text)

    ai_job_count = 0

    for title in titles:
        if any(term in title for term in AI_ROLE_TERMS):
            ai_job_count += 1

    career_ai_ratio = ai_job_count / len(titles) if titles else 0

    score = min(0.7 * career_ai_ratio + 0.3 * min(ai_hits, 2) / 2, 1.0)

    if bad_hits > 0:
        score -= 0.4

    return max(0.0, score)


def extract_features(candidate):
    text = get_all_text(candidate)
    profile = candidate.get("profile", {})
    signals = candidate.get("redrob_signals", {})
    years = profile.get("years_of_experience", 0)

    features = {
        "search_retrieval": normalize(count_evidence(text, SEARCH_RETRIEVAL_EVIDENCE), 12),
        "ranking_matching": normalize(count_evidence(text, RANKING_EVIDENCE), 10),
        "production_readiness": normalize(count_evidence(text, PRODUCTION_EVIDENCE), 14),
        "evaluation_maturity": normalize(count_evidence(text, EVALUATION_EVIDENCE), 8),
        "execution_ownership": normalize(count_evidence(text, OWNERSHIP_EVIDENCE), 8),
        "experience_fit": compute_experience_fit(years),
        "availability": compute_availability(signals),
        "authenticity": compute_authenticity(candidate),
        "role_relevance": compute_role_relevance(candidate),
    }

    features.update(extract_negative_flags(candidate))
    return features


def compute_experience_fit(years):
    if 5 <= years <= 9:
        return 1.0
    if years < 5:
        return max(0.0, years / 5)
    return max(0.0, 1 - ((years - 9) / 8))


def compute_availability(signals):
    if not signals:
        return 0.0

    open_to_work = 1.0 if signals.get("open_to_work_flag", False) else 0.2
    response_rate = signals.get("recruiter_response_rate", 0)
    saved = min(signals.get("saved_by_recruiters_30d", 0) / 10, 1)
    github = min(signals.get("github_activity_score", 0) / 100, 1)
    interview = signals.get("interview_completion_rate", 0)

    return min(
        0.30 * open_to_work
        + 0.25 * response_rate
        + 0.20 * saved
        + 0.10 * github
        + 0.15 * interview,
        1.0,
    )


def compute_authenticity(candidate):
    skills = candidate.get("skills", [])
    career = candidate.get("career_history", [])

    skill_text = " ".join(skill.get("name", "") for skill in skills).lower()
    career_text = " ".join(job.get("description", "") for job in career).lower()

    claims = sum(1 for term in AI_CLAIM_TERMS if term in skill_text)
    evidence = sum(1 for term in AI_CLAIM_TERMS if term in career_text)

    if claims == 0:
        return 0.7

    return min(evidence / claims, 1.0)


def extract_negative_flags(candidate):
    profile = candidate.get("profile", {})
    career = candidate.get("career_history", [])
    skills = candidate.get("skills", [])
    signals = candidate.get("redrob_signals", {})

    companies = [job.get("company", "").lower() for job in career]
    career_text = " ".join(job.get("description", "") for job in career).lower()
    summary_text = profile.get("summary", "").lower()

    consulting_jobs = [
        c for c in companies
        if any(service_company in c for service_company in CONSULTING_COMPANIES)
    ]

    consulting_only = len(career) > 0 and len(consulting_jobs) == len(career)

    current_company = profile.get("current_company", "").lower()
    current_consulting = any(c in current_company for c in CONSULTING_COMPANIES)

    skill_text = " ".join(skill.get("name", "") for skill in skills).lower()

    ai_claims = sum(1 for term in AI_CLAIM_TERMS if term in skill_text)
    ai_evidence = sum(1 for term in AI_CLAIM_TERMS if term in career_text)

    keyword_stuffer = ai_claims >= 5 and ai_evidence <= 1

    inactive_or_unresponsive = (
        signals.get("recruiter_response_rate", 1) < 0.15
        and signals.get("open_to_work_flag", False) is False
    )

    research_only = (
        "research" in profile.get("headline", "").lower()
        and "production" not in career_text
        and "deployed" not in career_text
    )

    limited_ownership = (
        "deployment was handled by the platform team" in career_text
        or "still building depth" in summary_text
        or "lighter on" in summary_text
        or "learning modern ml practice" in summary_text
        or "transitioning toward" in summary_text
    )

    return {
        "consulting_only": consulting_only,
        "current_consulting": current_consulting,
        "keyword_stuffer": keyword_stuffer,
        "inactive_or_unresponsive": inactive_or_unresponsive,
        "research_only": research_only,
        "limited_ownership": limited_ownership,
    }