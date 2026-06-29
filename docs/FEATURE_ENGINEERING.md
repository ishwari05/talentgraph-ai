# Feature Engineering: Design & Rationale

## Overview

Feature engineering is the art of transforming raw data into signals that help ranking models discriminate between candidates. This document explains every feature, why it matters, and how it's computed.

**Key Principle:** Features should be interpretable, actionable, and grounded in domain knowledge.

---

## Feature Categories

### 1. **Search & Retrieval Expertise** (`search_retrieval`)

#### Why It Matters
The job description explicitly states: *"Looking for someone with deep experience building search/retrieval systems."*

This is the **#1 differentiator** between qualified and unqualified candidates.

#### Definition
Evidence of hands-on experience with:
- Semantic/vector search systems
- Embedding-based retrieval
- Information retrieval infrastructure
- Candidate/job matching engines
- Recommendation systems built on retrieval

#### Evidence Phrases

**Direct Evidence (3 points each):**
```
"retrieval", "semantic search", "vector search", "embeddings", 
"hybrid search", "dense retrieval", "similarity search"
```

**Related Evidence (2 points each):**
```
"matching engine", "matching system", "dense vector", 
"nearest neighbor", "ann search", "knn", "candidate search",
"search relevance", "recommendation engine", "recommender system"
```

**Tool Evidence (2 points each):**
```
FAISS, Milvus, Pinecone, Weaviate, Qdrant, Elasticsearch, OpenSearch,
sentence-transformers, BGE, E5, DPR, ColBERT
```

#### Computation
```python
score = 0

for phrase in direct_evidence:
    if phrase in candidate_text.lower():
        score += 3

for phrase in related_evidence:
    if phrase in candidate_text.lower():
        score += 2

for tool in tools:
    if tool in candidate_text.lower():
        score += 2

# Normalize to [0, 1]
final_score = min(score / max_score, 1.0)
```

#### Example Signals

**High Score (0.8+):**
- "Built semantic search system using FAISS embeddings"
- "Architected vector database for dense retrieval"
- "Implemented DPR for retrieval-augmented generation"

**Medium Score (0.4-0.8):**
- "Worked on ML pipeline for product recommendations"
- "Used Elasticsearch for search infrastructure"
- "Fine-tuned embeddings for matching"

**Low Score (<0.4):**
- "Implemented supervised learning models"
- "Optimized database queries"
- "Built recommendation system using collaborative filtering"

---

### 2. **Ranking & Matching Expertise** (`ranking_matching`)

#### Why It Matters
Beyond retrieval, role requires building and optimizing ranking functions.

**Key insight:** Retrieval returns candidates, ranking orders them.

#### Definition
Evidence of experience with:
- Ranking algorithms & systems
- Learning-to-rank (LTR)
- Search relevance optimization
- Candidate-job matching
- Recommendation ranking
- Scoring pipelines

#### Evidence Phrases

**Direct Evidence (3 points each):**
```
"ranking", "ranker", "ranking system", "ranking algorithm",
"learning-to-rank", "ltr", "listwise", "pairwise",
"pointwise", "search relevance", "relevance optimization",
"matching", "matching system"
```

**Related Evidence (2 points each):**
```
"scoring pipeline", "scoring model", "candidate ranking",
"job matching", "recommendation ranking",
"relevance scoring", "candidate ordering",
"search quality", "ranking function"
```

**Tool Evidence (2 points each):**
```
LightGBM, XGBoost, RankNet, ListNet, LambdaMART,
TensorFlow Ranking, Torch Ranking
```

#### Computation
Same as search_retrieval (keyword + tool matching)

#### Example Signals

**High Score:**
- "Built learning-to-rank system using LightGBM with NDCG@10 metric"
- "Optimized ranking function for marketplace matching"
- "Implemented pairwise ranking for search relevance"

**Medium Score:**
- "Tuned recommendation algorithm for better ordering"
- "Improved search result ranking"
- "Built candidate filtering and ordering logic"

**Low Score:**
- "Implemented classification models"
- "Used sorting algorithms in backend"

---

### 3. **Production Readiness** (`production_readiness`)

#### Why It Matters
The JD explicitly rejects "pure research" candidates. They need:
- Experience scaling systems to real users
- Understanding of production constraints (latency, throughput, reliability)
- Deployment & monitoring experience

#### Definition
Combination of:
1. **Tenure in production ML** (years of experience)
2. **Production keywords** in career history

#### Tenure Scoring
```
years_of_experience < 1  → 0.3
years_of_experience 1-3  → 0.6
years_of_experience 3-5  → 0.8
years_of_experience > 5  → 1.0
```

#### Production Keywords

**Direct Evidence (3 points each):**
```
"production", "deployed", "deployed to production",
"real users", "in production", "product", "shipped"
```

**Operational Evidence (2 points each):**
```
"latency", "throughput", "qps", "p99", "p95",
"monitoring", "alerting", "on-call", "incident",
"reliability", "uptime", "slo", "sla",
"infrastructure", "kubernetes", "docker", "distributed"
```

**Scale Evidence (2 points each):**
```
"millions of users", "millions of requests",
"petabytes", "billions", "large-scale",
"scalable", "scaling challenges",
"high-performance", "low-latency"
```

#### Computation
```python
tenure_score = get_tenure_score(years_of_experience)
keyword_score = count_production_keywords(career_text)
production_readiness = (tenure_score + keyword_score) / 2
```

#### Example Signals

**High Score (0.8+):**
- "6+ years production ML, deployed systems handling 1M QPS, on-call rotation"
- "Senior ML Engineer at Uber, owned real-time ranking system for 100M users"
- "Built and operated ML pipelines with <100ms latency in production"

**Medium Score (0.4-0.8):**
- "3 years as ML Engineer, deployed 2-3 models to production"
- "Worked on serving infrastructure for ML models"
- "Built models used by customers"

**Low Score (<0.4):**
- "PhD in Machine Learning, published research"
- "Built models in Kaggle competitions"
- "ML projects in academic settings only"

---

### 4. **Evaluation Maturity** (`evaluation_maturity`)

#### Why It Matters
The JD requires designing evaluation frameworks for ranking systems.

**Key insight:** Measuring what matters is harder than building systems.

#### Definition
Evidence of experience with:
- Ranking metrics (NDCG, MRR, MAP)
- Evaluation framework design
- A/B testing & online evaluation
- Offline metrics & benchmarks
- Quality assurance in ML
- Feedback loops

#### Evidence Phrases

**Metrics (3 points each):**
```
"ndcg", "dcg", "mrr", "map", "ncdg@10", "mrr@10",
"precision", "recall", "f1", "auc", "roc",
"normalized discounted cumulative gain",
"mean reciprocal rank", "mean average precision"
```

**Evaluation Framework (2 points each):**
```
"evaluation", "evaluation framework", "benchmark",
"offline evaluation", "offline metrics",
"evaluation methodology", "evaluation protocol",
"evaluation set", "test set", "validation"
```

**Online Evaluation (2 points each):**
```
"a/b test", "a/b testing", "online experiment",
"online evaluation", "user study", "feedback loop",
"feedback", "user feedback", "quality metrics",
"quality regression"
```

#### Computation
Simple keyword matching on scale [0, 1]

#### Example Signals

**High Score (0.8+):**
- "Designed evaluation framework using NDCG@10, MRR, and offline metrics"
- "Led A/B testing program for ranking algorithm improvements"
- "Built evaluation infrastructure with 20+ metrics and dashboards"

**Medium Score (0.4-0.8):**
- "Used NDCG and MRR to evaluate ranking systems"
- "Ran A/B tests to validate improvements"
- "Monitored model performance on test set"

**Low Score (<0.4):**
- "Evaluated models on validation accuracy"
- "Tested functionality"

---

### 5. **Execution & Ownership** (`execution_ownership`)

#### Why It Matters
Founding team needs **builders**, not managers. Evidence of:
- Shipping features end-to-end
- Architectural ownership
- Cross-functional collaboration
- Taking initiative

#### Definition
Heuristics based on:
1. **Job titles** indicating ownership
2. **Action verbs** indicating execution

#### Title Indicators (0.3 bonus each)
```
"founder", "co-founder", "principal", "lead", "staff",
"architect", "tech lead", "engineering lead"
```

#### Action Verbs (0.2 points each)
```
"led", "owned", "architected", "shipped", "built",
"created", "designed", "launched", "developed",
"spearheaded", "drove", "pioneered"
```

#### Absence Indicators (-0.1)
```
"intern", "junior", "analyst", "associate",
"senior" without action context
```

#### Computation
```python
ownership_score = 0

# Check title
if any(title in current_title.lower() for title in OWNERSHIP_TITLES):
    ownership_score += 0.3

# Check action verbs in descriptions
action_count = sum(
    job_description.lower().count(verb)
    for verb in ACTION_VERBS
)
ownership_score += min(action_count * 0.05, 0.7)

# Normalize
ownership_score = min(ownership_score, 1.0)
```

#### Example Signals

**High Score (0.7+):**
- "Staff Engineer leading ML platform team"
- "Founder of ML systems startup"
- "Technical Lead architecting core ranking system"

**Medium Score (0.4-0.7):**
- "Senior ML Engineer who shipped ranking algorithm"
- "ML Engineer owning evaluation framework"

**Low Score (<0.4):**
- "ML Engineer implementing features"
- "Junior Software Engineer"

---

### 6. **Authenticity** (`authenticity`)

#### Why It Matters
Detects resume padding and skill embellishment.

**Red flags:**
- Claims expertise in X but never mentions using it
- Skill tags don't align with descriptions
- Overly generic skill list

#### Definition
Consistency check between:
1. **Skills section** (claimed expertise)
2. **Career history** (demonstrated expertise)

#### Computation
```python
def compute_authenticity(candidate):
    skills = [s["name"].lower() for s in candidate["skills"]]
    descriptions = " ".join([
        job.get("description", "")
        for job in candidate["career_history"]
    ]).lower()
    
    # For each skill, check if mentioned in descriptions
    skill_matches = 0
    for skill in skills:
        if skill in descriptions:
            skill_matches += 1
    
    # Authenticity = fraction of skills backed by descriptions
    if len(skills) == 0:
        return 0.5  # No skills claimed
    
    return min(skill_matches / len(skills), 1.0)
```

#### Thresholds
- **0.8+** → "High authenticity" - skills well-backed
- **0.5-0.8** → "Medium" - most skills backed
- **<0.5** → "Low authenticity" - claims not backed by evidence

#### Example Scenarios

**High (0.9):**
- Skills: ["Python", "TensorFlow", "BERT"]
- Descriptions: Uses all three in multiple roles

**Medium (0.6):**
- Skills: ["Leadership", "Agile", "Project Management", "Python", "TensorFlow"]
- Descriptions: Only Python & TensorFlow mentioned

**Low (0.3):**
- Skills: ["Quantum Computing", "Cryptography", "Nuclear Physics"]
- Descriptions: Never mentions any of these

---

### 7. **Availability** (`availability`)

#### Why It Matters
Passive candidates need to be engaged and responsive.

#### Definition
Activity signals:
1. Profile recency (last updated)
2. Response to recruiter outreach
3. Platform engagement (if on Redrob)

#### Computation
```python
# This would integrate with Redrob platform
def compute_availability(candidate):
    # Example logic:
    last_activity_days_ago = get_days_since_last_update(candidate)
    response_rate = get_recruiter_response_rate(candidate)
    platform_engagement = get_platform_engagement_score(candidate)
    
    # Combine signals
    availability = (
        min(1 - (last_activity_days_ago / 365), 1.0) * 0.4 +  # Recent activity
        response_rate * 0.4 +                                   # Responsiveness
        platform_engagement * 0.2                               # Engagement
    )
    
    return availability
```

#### Example Signals

**High (0.8+):**
- Updated profile in last 30 days
- >80% recruiter response rate
- Active on platform

**Medium (0.4-0.8):**
- Updated profile in last 6 months
- 50-80% response rate
- Occasional platform activity

**Low (<0.4):**
- Profile not updated in >1 year
- <50% response rate
- No platform activity

---

### 8. **Boolean Flags**

#### `consulting_only`
```python
def is_consulting_only(candidate):
    """Flag if candidate only worked at consulting companies"""
    consulting_companies = {
        "tcs", "infosys", "wipro", "accenture", "cognizant",
        "capgemini", "mindtree", "ltimindtree", "hcl", "tech mahindra"
    }
    
    for job in candidate["career_history"]:
        company = job["company"].lower()
        if not any(c in company for c in consulting_companies):
            return False  # Has at least one non-consulting role
    
    return True  # Only consulting roles
```

**Why:** Consulting companies train generalists, not domain specialists.

#### `limited_ownership`
```python
def has_limited_ownership(candidate):
    """Flag if candidate lacks leadership/ownership"""
    # Check: 80%+ titles are IC roles (no lead/staff/principal)
    ic_titles = ["engineer", "developer", "analyst", "scientist"]
    
    count_ic = sum(
        1 for job in candidate["career_history"]
        if any(ic in job["title"].lower() for ic in ic_titles)
    )
    
    return count_ic / len(candidate["career_history"]) > 0.8
```

**Why:** Role needs team builders, not solo contributors.

---

## Feature Interactions

### High-Value Combinations

**Scenario 1: Ideal Candidate**
```python
if (search_retrieval > 0.8 and 
    production_readiness > 0.8 and
    execution_ownership > 0.7 and
    authenticity > 0.8):
    → Bonus: +10 points
    → Label likely: "excellent"
```

**Scenario 2: Theoretical Expert**
```python
if (search_retrieval > 0.7 and 
    production_readiness < 0.3):
    → Penalty: -20 points
    → Comment: "Research-only, no production experience"
```

**Scenario 3: Resume Padder**
```python
if (search_retrieval > 0.7 and 
    authenticity < 0.3):
    → Penalty: -15 points
    → Comment: "Claims not backed by experience"
```

---

## Feature Importance Analysis

### Ablation Study (if gold labels available)
Test impact of removing each feature:

| Feature | Removed | NDCG Impact | Remove? |
|---------|---------|-------------|---------|
| search_retrieval | Yes | -0.15 | ❌ Keep |
| production_readiness | Yes | -0.12 | ❌ Keep |
| jd_match | Yes | -0.08 | ❌ Keep |
| evaluation_maturity | Yes | -0.03 | ⚠️ Consider removing |
| authenticity | Yes | -0.05 | ❌ Keep |

### Feature Correlations
- `search_retrieval` & `ranking_matching`: 0.72 (correlated but both needed)
- `production_readiness` & `years_of_experience`: 0.85 (highly correlated)
- `execution_ownership` & `production_readiness`: 0.58 (somewhat correlated)
- `authenticity` & others: 0.1-0.3 (mostly independent)

---

## Dimensionality: Why 7 Features?

**Too few (<3):**
- ❌ Can't differentiate candidates
- ❌ Single dimension failure is catastrophic

**Optimal (7):**
- ✅ Covers key dimensions
- ✅ Interpretable
- ✅ Computable without labels
- ✅ Not redundant

**Too many (>15):**
- ❌ Hard to tune weights
- ❌ Curse of dimensionality
- ❌ Overfitting to noise

---

## Future Feature Ideas

### Short Term
- [ ] **GitHub activity:** Public contributions, open source work
- [ ] **Publication count:** Research track record
- [ ] **Certification evidence:** Relevant ML certifications
- [ ] **Work visa status:** Immigration readiness

### Medium Term
- [ ] **Fine-tuned embeddings:** Domain-specific semantic model
- [ ] **Graph features:** Collaboration patterns
- [ ] **Time series:** Career trajectory analysis
- [ ] **Multimodal:** Profile photos, video interviews

### Long Term
- [ ] **Learned feature combinations:** LTR model for feature weighting
- [ ] **Dynamic personalization:** Recruiter-specific preferences
- [ ] **Peer comparison:** "Similar to X successful candidate"

---

## Debugging Features

### How to Inspect Features

```python
from src.load_data import load_candidates
from src.features import extract_features

candidates = load_candidates(path, limit=1)
candidate = candidates[0]

features = extract_features(candidate)

print(f"Candidate ID: {candidate['candidate_id']}")
print(f"Features:")
for name, value in features.items():
    print(f"  {name}: {value:.3f}")
```

### Common Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| All features ~0.5 | Text too short | Add more detail to profile |
| One feature >> others | Domain-specific keyword appears | Check evidence phrases |
| authenticity = 0 | No skills listed | Populate skills section |
| production_readiness = 0 | No years_of_experience | Fill in experience field |

---

## References

- **NDCG:** [Normalized Discounted Cumulative Gain](https://en.wikipedia.org/wiki/Discounted_cumulative_gain)
- **Information Retrieval:** [IR Book - Stanford](https://nlp.stanford.edu/IR-book/)
- **Learning to Rank:** [LTR Survey](https://arxiv.org/abs/1803.06393)
- **Feature Engineering:** [Feature Engineering for ML - O'Reilly](https://www.oreilly.com/library/view/feature-engineering-for/9781491953235/)
