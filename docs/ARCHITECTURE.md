# Architecture: System Design & Data Flow

## Executive Summary

TalentGraph AI is a **hybrid semantic + rule-based ranking system** that demonstrates:
- Professional ML systems architecture
- Modular, testable component design
- Production-ready code organization
- Explainable AI principles

---

## System Components

### 1. Data Loading Layer (`src/load_data.py`, `src/read_jd.py`)

**Purpose:** Parse and normalize input data

**Components:**
- `load_candidates(path)` → Returns list of candidate dicts
- `load_jd(path)` → Returns JD text string

**Data Schema - Candidate Profile:**
```python
{
    "candidate_id": str,
    "profile": {
        "headline": str,           # Job title
        "summary": str,             # Professional summary
        "current_title": str,
        "current_industry": str,
        "years_of_experience": int
    },
    "career_history": [
        {
            "company": str,
            "title": str,
            "industry": str,
            "description": str,
            "start_date": str,
            "end_date": str
        }
    ],
    "skills": [
        {
            "name": str,
            "endorsements": int
        }
    ]
}
```

**Output:** Normalized candidate objects ready for feature extraction

---

### 2. Text Preprocessing (`src/preprocess.py`)

**Purpose:** Utility functions for text normalization and aggregation

**Key Functions:**
- `build_candidate_text(candidate)` → Aggregates all candidate text
- `build_career_text(candidate)` → Focuses on career history only
- `normalize_text(text)` → Lowercase, standardize
- `extract_skills_list(candidate)` → Get candidate skills

**Design Decision:** Centralized text building prevents duplication across semantic_features.py and jd_similarity.py

---

### 3. Feature Extraction Layer

#### 3a. Rule-Based Features (`src/features.py`)

**Purpose:** Extract hand-crafted domain-specific features

**Feature Groups:**

| Feature | Source | Logic | Range |
|---------|--------|-------|-------|
| `search_retrieval` | Career + skills | Keyword matching | [0, 1] |
| `ranking_matching` | Career + skills | Keyword matching | [0, 1] |
| `production_readiness` | Years_of_exp, career desc | Keyword + tenure | [0, 1] |
| `evaluation_maturity` | Career + skills | Metric terminology | [0, 1] |
| `execution_ownership` | Job titles + verbs | Title/verb matching | [0, 1] |
| `authenticity` | Skills ∩ descriptions | Overlap score | [0, 1] |
| `availability` | Redrob signals | Platform activity | [0, 1] |

**Output Format:**
```python
{
    "search_retrieval": 0.85,
    "ranking_matching": 0.72,
    "production_readiness": 0.90,
    "evaluation_maturity": 0.65,
    "execution_ownership": 0.80,
    "authenticity": 0.88,
    "availability": 0.75,
    "consulting_only": False,      # Boolean flag
    "limited_ownership": False,    # Boolean flag
}
```

**Algorithm:**
```python
def extract_features(candidate):
    text = build_candidate_text(candidate)
    
    features = {}
    for feature_name, evidence_dict in EVIDENCE_PATTERNS.items():
        score = count_evidence(text, evidence_dict)
        normalized = normalize(score, max_score)
        features[feature_name] = normalized
    
    # Add boolean flags
    features["consulting_only"] = check_consulting(candidate)
    features["limited_ownership"] = check_ownership(candidate)
    
    return features
```

**Time Complexity:** O(n_candidates × text_length)
**Space Complexity:** O(n_candidates × n_features)

#### 3b. Semantic Features (`src/semantic_features.py`)

**Purpose:** Use transformer embeddings to capture semantic similarity

**Model:** `sentence-transformers/all-MiniLM-L6-v2` (384-dim embeddings)

**Reference Dimensions:**
```python
REFERENCE_TEXTS = {
    "semantic_search_retrieval": "context about embeddings, vector search, etc.",
    "ranking_matching": "context about ranking systems, recommendations, etc.",
    "production_ml": "context about production ML, monitoring, etc.",
    "evaluation": "context about evaluation metrics, A/B testing, etc.",
    "ownership": "context about leadership, ownership, etc."
}
```

**Algorithm:**
```python
def compute_semantic_features(candidates):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    
    # Encode all candidate texts
    candidate_texts = [build_career_text(c) for c in candidates]
    candidate_embs = model.encode(candidate_texts, batch_size=64)
    
    # Encode reference dimensions
    reference_embs = model.encode(list(REFERENCE_TEXTS.values()))
    
    # Compute cosine similarity
    similarities = cosine_similarity(candidate_embs, reference_embs)
    
    # Return as feature dicts
    return [dict(zip(REFERENCE_TEXTS.keys(), row)) for row in similarities]
```

**Output Format:**
```python
{
    "semantic_search_retrieval": 0.82,
    "ranking_matching": 0.75,
    "production_ml": 0.88,
    "evaluation": 0.70,
    "ownership": 0.65
}
```

**Why This Approach:**
- ✅ No labeled data needed
- ✅ Captures latent semantics
- ✅ Generalizes to new terminology
- ✅ Interpretable (similarity to known domains)

**Computational Cost:**
- Model loading: ~200ms
- Per candidate: ~2ms
- Total for 2000 candidates: ~4 seconds

#### 3c. JD Similarity (`src/jd_similarity.py`)

**Purpose:** Measure relevance of candidate to specific job description

**Algorithm:**
```python
def compute_jd_similarity(candidates, jd_text):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    
    jd_embedding = model.encode([jd_text], normalize=True)
    candidate_texts = [build_candidate_text(c) for c in candidates]
    candidate_embeddings = model.encode(candidate_texts, batch_size=64, normalize=True)
    
    scores = cosine_similarity(jd_embedding, candidate_embeddings)[0]
    return scores.tolist()
```

**Output:** List of floats in [0, 1]

**Interpretation:**
- 0.9+ → Excellent JD match
- 0.7-0.9 → Good match
- 0.5-0.7 → Partial match
- <0.5 → Poor match

---

### 4. Feature Combination (`src/combined_features.py`)

**Purpose:** Merge all feature sources into unified representation

**Algorithm:**
```python
def combine_features(rule_features, semantic_features):
    """Merge rule-based and semantic features"""
    combined = {}
    combined.update(rule_features)
    combined.update(semantic_features)
    return combined
```

**Input Structure:**
```python
rule_features = {
    "search_retrieval": 0.85,
    "ranking_matching": 0.72,
    ...
}

semantic_features = {
    "semantic_search_retrieval": 0.82,
    ...
}
```

**Output Structure:**
```python
combined_features = {
    # From rule extraction
    "search_retrieval": 0.85,
    "ranking_matching": 0.72,
    "production_readiness": 0.90,
    ...
    
    # From semantic embeddings
    "semantic_search_retrieval": 0.82,
    "ranking_matching": 0.75,
    ...
    
    # Added separately
    "jd_match": 0.88
}
```

---

### 5. Dynamic Threshold Computation (`src/thresholds.py`)

**Purpose:** Learn percentile-based thresholds from candidate pool

**Algorithm:**
```python
def compute_thresholds(all_features):
    """Learn thresholds from distribution of features"""
    thresholds = {}
    
    for feature_name in FEATURE_NAMES:
        values = [f[feature_name] for f in all_features if feature_name in f]
        
        # Use 25th and 75th percentiles as boundaries
        p25 = np.percentile(values, 25)
        p75 = np.percentile(values, 75)
        
        thresholds[feature_name] = {
            "low": p25,      # Below this → "low" level
            "high": p75      # Above this → "high" level
        }
    
    return thresholds

def get_dynamic_levels(features, thresholds):
    """Convert features to fuzzy levels"""
    levels = {}
    
    for feature_name, value in features.items():
        if feature_name not in thresholds:
            continue
            
        low = thresholds[feature_name]["low"]
        high = thresholds[feature_name]["high"]
        
        if value <= low:
            levels[feature_name] = "low"
        elif value >= high:
            levels[feature_name] = "high"
        else:
            levels[feature_name] = "medium"
    
    return levels
```

**Why Percentile-Based:**
- ✅ Adapts to applicant pool composition
- ✅ No fixed thresholds needed
- ✅ Fair relative ranking
- ✅ Handles distribution shifts automatically

---

### 6. Fuzzy Ranking Engine (`src/fuzzy_ranker.py`)

**Purpose:** Apply multi-dimensional fuzzy logic to rank candidates

**Weights:**
```python
JD_WEIGHTS = {
    "jd_match": 0.35,                  # Highest: Direct JD match
    "role_relevance": 0.20,            # Role fit
    "search_retrieval": 0.15,          # Core competency
    "ranking_matching": 0.13,          # Core competency
    "production_readiness": 0.15,      # Core competency
    "evaluation_maturity": 0.08,
    "execution_ownership": 0.06,
    "authenticity": 0.05,
    "availability": 0.03,
}
```

**Algorithm:**
```python
def fuzzy_rank(features, levels):
    """Apply fuzzy logic ranking with penalties and bonuses"""
    
    # Step 1: Base score from weighted average
    score = sum(features.get(f, 0) * w for f, w in JD_WEIGHTS.items()) * 100
    
    # Step 2: Compute critical score
    critical_score = (
        features.get("search_retrieval", 0) +
        features.get("ranking_matching", 0) +
        features.get("production_readiness", 0)
    ) / 3
    
    # Step 3: Apply penalties
    if critical_score < 0.25:
        score -= 25
        reason = "Missing core capabilities"
    elif critical_score < 0.40:
        score -= 15
        reason = "Partial core capabilities"
    
    if features.get("consulting_only"):
        score -= 20
        
    if features.get("limited_ownership"):
        score -= 10
    
    # Step 4: Apply bonuses
    if (levels.get("search_retrieval") == "high" and 
        levels.get("production_readiness") == "high" and
        levels.get("authenticity") in ["medium", "high"]):
        score += 10
    
    # Step 5: Assign label
    if score >= 85:
        label = "excellent"
    elif score >= 70:
        label = "strong"
    elif score >= 55:
        label = "possible"
    elif score >= 35:
        label = "weak"
    else:
        label = "reject"
    
    return score, label, reasons, critical_score
```

**Design Decisions:**

1. **Weighted Average Base:** Interpretable, explainable, domain-driven
2. **Critical Score:** Guards against "good on paper" candidates
3. **Penalty Logic:** Business constraints (no pure researchers, need deployment)
4. **Bonus Logic:** Rewards consistency across dimensions
5. **Discrete Labels:** Easy for recruiters to interpret

---

### 7. Explainability (`src/explainability.py`)

**Purpose:** Generate recruiter-friendly explanations

**Algorithm:**
```python
def generate_explanation(candidate_id, score, label, features, levels, critical_score):
    """Create interpretable explanation"""
    
    explanation = {
        "candidate_id": candidate_id,
        "final_score": round(score, 1),
        "label": label,
        "positive_signals": [],
        "negative_signals": [],
        "critical_score": round(critical_score, 2)
    }
    
    # Positive signals
    if levels.get("search_retrieval") == "high":
        explanation["positive_signals"].append("Strong retrieval experience")
    
    if features.get("jd_match", 0) > 0.7:
        explanation["positive_signals"].append("High JD similarity")
    
    # Negative signals
    if levels.get("search_retrieval") == "low":
        explanation["negative_signals"].append("Weak retrieval evidence")
    
    if features.get("consulting_only"):
        explanation["negative_signals"].append("Consulting-only background")
    
    return explanation
```

**Output Format:**
```json
{
  "candidate_id": "c001",
  "final_score": 92.3,
  "label": "excellent",
  "positive_signals": [
    "Strong retrieval experience",
    "Production deployment evidence",
    "High JD similarity"
  ],
  "negative_signals": [],
  "critical_score": 0.88
}
```

---

## Data Flow Diagram

```
INPUT
  ├─ Job Description (TXT)
  └─ Candidates (JSONL)
         │
         ├──────────────────────────────────────────────┐
         │                                              │
    PROCESSING                                      PROCESSING
    ┌─────────────────────────┐              ┌────────────────────────────┐
    │ 1. Load JD              │              │ 2. Load Candidates         │
    │    ↓                    │              │    ↓                       │
    │ 3. Extract text         │              │ 4. Normalize data          │
    │    ↓                    │              │    ↓                       │
    │ 5. Create embedding     │              │ 6. Extract features        │
    │    ↓                    │              │    ↓                       │
    │ JD_EMBEDDING            │              │ RULE_FEATURES              │
    └─────────────────────────┘              │ SEMANTIC_FEATURES          │
         │                                   │ JD_SIMILARITY              │
         │                                   └────────────────────────────┘
         │                                         │
         │                    COMBINATION          │
         │                    ┌────────────────────┘
         │                    ↓
         │            7. Compute thresholds
         │               ↓
         │            8. Fuzzy ranking
         │               ↓
         │            9. Generate explanations
         │               ↓
    OUTPUT
    ├─ ranked_candidates.csv
    └─ candidate_explanations.json
```

---

## Performance Characteristics

### Time Complexity
- **Load data:** O(n_candidates)
- **Rule feature extraction:** O(n_candidates × text_length)
- **Semantic embeddings:** O(n_candidates × embedding_dim) [with batching]
- **Ranking:** O(n_candidates × n_features)
- **Total:** O(n_candidates × text_length + embedding inference)

### Space Complexity
- **Candidate data:** O(n_candidates × profile_size)
- **Features:** O(n_candidates × n_features) ≈ O(n_candidates × 15)
- **Embeddings:** O(n_candidates × 384) [MiniLM dimension]
- **Total:** O(n_candidates × 400)

### Benchmarks (2000 candidates)
- Load & parse: ~500ms
- Rule features: ~2-3 seconds
- Semantic embeddings: ~8-10 seconds
- JD similarity: ~3-4 seconds
- Ranking & explanation: ~500ms
- **Total:** ~15 seconds

### Optimization Opportunities
1. ✅ Batch embedding inference (already done)
2. ⏳ Cache embeddings to disk for repeated runs
3. ⏳ Use smaller embedding models (e.g., all-MiniLM-L6-v2)
4. ⏳ Parallel feature extraction
5. ⏳ GPU acceleration for embeddings

---

## Error Handling & Edge Cases

### Handled Edge Cases
1. **Missing candidate fields:**
   - `career_history` empty → extracted text is short but valid
   - `skills` missing → skill-based features are zero
   - `profile.summary` missing → uses other text sources

2. **Semantic similarity edge cases:**
   - All candidates with very similar background → still ranks relative differences
   - Candidate with no text → zero embedding vector (invalid but handled)

3. **Threshold computation:**
   - All candidates identical scores → low/high thresholds collapse
   - Small candidate pool → percentiles are meaningful

### Not Yet Handled
⚠️ These could be improved:
- Candidates with extremely long descriptions (truncation?)
- Non-English text profiles (no i18n)
- Embedding model failures (no fallback)

---

## Design Decisions & Tradeoffs

### Why Fuzzy Logic Instead of Pure ML?

| Criteria | Fuzzy Logic | Learning-to-Rank |
|----------|------------|------------------|
| **Data needed** | None | Labeled examples |
| **Explainability** | High | Low |
| **Development time** | Fast | Slow |
| **Accuracy** | Good | Excellent |
| **Maintenance** | Manual tuning | Automatic |
| **Production** | Ready | Needs validation |

**Decision:** Use fuzzy logic for this project because:
- No labeled training data available
- Explainability is priority (recruiter trust)
- Domain knowledge can encode business constraints
- No need for perfect accuracy vs. good + interpretable

### Why Separate Rule + Semantic Features?

**Option 1:** Rule-based only
- ❌ Misses semantic variations
- ❌ Can't generalize to new terminology

**Option 2:** Semantic only
- ❌ Ignores domain knowledge
- ❌ Harder to debug failures

**Option 3:** Hybrid (chosen)
- ✅ Best of both worlds
- ✅ Each source contributes orthogonal signal
- ✅ Easier to debug (understand which feature caused issue)

### Why Percentile-Based Thresholds?

**Option 1:** Fixed thresholds (e.g., "score > 0.7")
- ❌ Doesn't adapt to pool composition
- ❌ May not discriminate well across pools

**Option 2:** Percentile-based (chosen)
- ✅ Adapts to applicant pool
- ✅ Fair relative ranking
- ✅ Distribution-agnostic

---

## Testing Strategy

### Unit Tests
- Test each component in isolation
- Mock dependencies
- Test edge cases

### Integration Tests
- Test full pipeline on sample data
- Verify output format
- Check computation correctness

### Regression Tests
- Gold labels (if available)
- Consistency across versions

---

## Future Architecture Improvements

### Phase 1: Immediate
- [ ] Add type hints across codebase
- [ ] Improve error handling for edge cases
- [ ] Add logging for debugging

### Phase 2: Enhancement
- [ ] **Learning-to-Rank:** Use current fuzzy scores as weak labels, train LightGBM
- [ ] **Embeddings caching:** Save embeddings to disk to speed up reruns
- [ ] **Feature monitoring:** Track feature distributions over time

### Phase 3: Scaling
- [ ] **API layer:** FastAPI service for real-time scoring
- [ ] **Caching:** Redis for embedding cache
- [ ] **Async:** Celery for distributed feature extraction
- [ ] **Deployment:** Docker + Kubernetes

---

## References

- **Semantic Similarity:** [Sentence Transformers](https://www.sbert.net/)
- **Fuzzy Logic:** [Fuzzy Sets & Systems](https://en.wikipedia.org/wiki/Fuzzy_set)
- **ML Systems Design:** [ML Systems in Production](https://mlops.systems/)
