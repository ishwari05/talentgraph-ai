# Evaluation: Metrics, Baselines & Methodology

## Overview

This document explains how to evaluate the candidate ranking system, including:
- Evaluation metrics (NDCG, MRR, Precision@k)
- Baseline comparisons
- Interpretation guidelines
- A/B testing methodology

---

## Evaluation Metrics

### Why Multiple Metrics?

Different metrics answer different questions:

| Metric | Question | Use Case |
|--------|----------|----------|
| **Precision@k** | "How many top-k are good?" | Quick ranking quality |
| **MRR** | "How fast do we find first good?" | Candidate identification speed |
| **NDCG@k** | "How well ordered are top-k?" | Full ranking quality |
| **AUC-ROC** | "How well does system discriminate?" | Overall discrimination ability |

---

## Metric Definitions

### 1. Precision@k

**Formula:**
$$P@k = \frac{\text{# relevant in top-k}}{k}$$

**Example:**
```
Top 10 ranking:
Rank 1: c001 (relevant ✓)
Rank 2: c042 (relevant ✓)
Rank 3: c283 (not relevant ✗)
Rank 4: c145 (relevant ✓)
...
Rank 10: c998 (not relevant ✗)

P@10 = 5 / 10 = 0.50
```

**Interpretation:**
- 0.0-0.3 → Poor (many false positives)
- 0.3-0.7 → Good (balanced)
- 0.7-1.0 → Excellent (highly relevant top-k)

**Use Case:** Recruiter looking at top 10 candidates

---

### 2. Mean Reciprocal Rank (MRR)

**Formula:**
$$MRR = \frac{1}{|Q|} \sum_{i=1}^{|Q|} \frac{1}{\text{rank of first relevant}}$$

**Example:**
```
Query 1: First relevant at rank 2 → 1/2 = 0.50
Query 2: First relevant at rank 5 → 1/5 = 0.20
Query 3: First relevant at rank 1 → 1/1 = 1.00

MRR = (0.50 + 0.20 + 1.00) / 3 = 0.57
```

**Interpretation:**
- 0.0-0.3 → Poor (need to look far)
- 0.3-0.7 → Good (first relevant within top 3)
- 0.7-1.0 → Excellent (first relevant at rank 1-2)

**Use Case:** "How quickly do we find a good candidate?"

---

### 3. Normalized Discounted Cumulative Gain (NDCG@k)

**Formula:**
$$NDCG@k = \frac{DCG@k}{IDCG@k}$$

Where:
$$DCG@k = \sum_{i=1}^{k} \frac{2^{\text{rel}_i} - 1}{\log_2(i+1)}$$

**Why the formula?**
- $2^{\text{rel}_i} - 1$: Emphasize relevance (exponential)
- $\log_2(i+1)$: Discount position (rank 1 worth more than rank 10)

**Example with grades (0-3 relevance scale):**
```
Ranking:
Rank 1: relevance=3 → (2^3-1)/log(2) = 7/1.0 = 7.0
Rank 2: relevance=2 → (2^2-1)/log(3) = 3/1.6 = 1.9
Rank 3: relevance=3 → (2^3-1)/log(4) = 7/2.0 = 3.5
Rank 4: relevance=0 → (2^0-1)/log(5) = 0/2.3 = 0.0
Rank 5: relevance=1 → (2^1-1)/log(6) = 1/2.6 = 0.4

DCG@5 = 7.0 + 1.9 + 3.5 + 0.0 + 0.4 = 12.8

Ideal ranking (if all rel=3):
Rank 1: 7.0
Rank 2: 1.9
Rank 3: 3.5
...
IDCG@5 = 15.2

NDCG@5 = 12.8 / 15.2 = 0.84
```

**Interpretation:**
- 0.0-0.5 → Poor
- 0.5-0.8 → Good
- 0.8-1.0 → Excellent

**Use Case:** Best metric for ranked retrieval (accounts for position & relevance)

---

### 4. Area Under ROC Curve (AUC-ROC)

**Formula:**
$$\text{AUC} = P(\text{score}_{\text{relevant}} > \text{score}_{\text{not relevant}})$$

**Example:**
```
Random ranking: AUC = 0.50
Perfect ranking: AUC = 1.00
Our system: AUC = 0.78
```

**Interpretation:**
- 0.5 → No discrimination (random)
- 0.5-0.7 → Weak discrimination
- 0.7-0.8 → Good discrimination
- 0.8-0.9 → Excellent discrimination
- 0.9-1.0 → Outstanding discrimination

**Use Case:** Overall system discrimination ability

---

## Baselines

### Baseline 1: Keyword Matching (TF-IDF)

**Algorithm:**
```python
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Build TF-IDF vectors
tfidf = TfidfVectorizer(max_features=500)
jd_vector = tfidf.fit_transform([jd_text])

# 2. Score each candidate
candidate_vectors = tfidf.transform(candidate_texts)
scores = cosine_similarity(jd_vector, candidate_vectors)[0]

# 3. Rank by score
ranking = sorted(zip(candidates, scores), key=lambda x: x[1], reverse=True)
```

**Strengths:**
- ✅ Simple, interpretable
- ✅ No embedding model needed
- ✅ Fast

**Weaknesses:**
- ❌ No semantic understanding
- ❌ Misses terminology variations
- ❌ No domain knowledge

**Expected Performance:**
- Precision@10: 0.3-0.5
- MRR: 0.2-0.4
- NDCG@10: 0.35-0.55

---

### Baseline 2: Random Ranking

**Algorithm:**
```python
import random
ranking = random.shuffle(candidates)
```

**Purpose:** Lower bound on performance

**Expected Performance:**
- Precision@10: ~0.1 (random)
- MRR: ~0.1
- NDCG@10: ~0.1-0.2
- AUC-ROC: 0.50

---

### Baseline 3: All-MiniLM Semantic Similarity

**Algorithm:**
```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

jd_emb = model.encode(jd_text)
candidate_embs = model.encode(candidate_texts)

scores = cosine_similarity([jd_emb], candidate_embs)[0]
ranking = sorted(zip(candidates, scores), key=lambda x: x[1], reverse=True)
```

**Strengths:**
- ✅ Semantic understanding
- ✅ Generalizes to new terminology
- ✅ Pretrained, no fine-tuning needed

**Weaknesses:**
- ❌ No domain knowledge
- ❌ Treats all signals equally
- ❌ Doesn't capture role-specific requirements

**Expected Performance:**
- Precision@10: 0.4-0.6
- MRR: 0.35-0.55
- NDCG@10: 0.50-0.70

---

## TalentGraph Hybrid Ranker

### Algorithm

Combines:
1. **Rule-based features** (domain knowledge)
2. **Semantic embeddings** (semantic understanding)
3. **Fuzzy logic** (business constraints)

**Expected Performance:**
- Precision@10: 0.6-0.8 ✅ Better than baselines
- MRR: 0.55-0.75 ✅ Better than baselines
- NDCG@10: 0.65-0.85 ✅ Better than baselines
- AUC-ROC: 0.80-0.92 ✅ Better than baselines

### Why Better?

```
TF-IDF: "machine learning" in JD → matches "machine learning" in resume
                                     (exact match only)

Semantic: "machine learning" in JD → matches "deep learning", "neural networks"
                                     (semantic variations)

Hybrid: "machine learning" in JD → matches "deep learning" (semantic)
                               + highlights "production ML" (rule)
                               + penalizes if "research-only" (rule)
                               (context-aware ranking)
```

---

## Evaluation Methodology

### Step 1: Prepare Gold Labels

**Gold labels:** Human-annotated relevance judgments

**Format:**
```python
gold_labels = {
    "c001": 3,  # Excellent fit
    "c042": 2,  # Good fit
    "c283": 1,  # Weak fit
    "c145": 0,  # Not a fit
    ...
}
```

**Scale:**
- 3 = Excellent fit (would hire)
- 2 = Good fit (would interview)
- 1 = Weak fit (might interview)
- 0 = Not a fit (would reject)

### Step 2: Generate Rankings

```python
from src.features import extract_features
from src.semantic_features import compute_semantic_features
from src.fuzzy_ranker import fuzzy_rank

# Generate TalentGraph rankings
talentgraph_scores = [...]
talentgraph_ranking = sorted(zip(candidates, talentgraph_scores), 
                             key=lambda x: x[1], reverse=True)

# Generate baseline rankings
tfidf_ranking = [...]
semantic_ranking = [...]
```

### Step 3: Compute Metrics

```python
from sklearn.metrics import ndcg_score, roc_auc_score

# NDCG@10
ndcg_talentgraph = ndcg_score(
    [gold_labels],  # True relevances
    [talentgraph_scores],  # Predicted scores
    k=10
)

# MRR
def compute_mrr(ranking, gold_labels):
    for rank, candidate in enumerate(ranking, 1):
        if gold_labels[candidate["id"]] > 0:
            return 1.0 / rank
    return 0.0

mrr_talentgraph = compute_mrr(talentgraph_ranking, gold_labels)

# Precision@10
def compute_precision_at_k(ranking, gold_labels, k=10):
    relevant = sum(1 for c in ranking[:k] if gold_labels[c["id"]] > 0)
    return relevant / k

p10_talentgraph = compute_precision_at_k(talentgraph_ranking, gold_labels, k=10)

# AUC-ROC
auc_talentgraph = roc_auc_score(
    gold_labels_binary,  # Binary: relevant (1) vs not (0)
    talentgraph_scores
)
```

### Step 4: Compare Baselines

```
Metric        | Random  | TF-IDF  | Semantic | TalentGraph
──────────────────────────────────────────────────────────
Precision@10  | 0.10    | 0.42    | 0.58     | 0.72 ✅
MRR           | 0.10    | 0.35    | 0.52     | 0.68 ✅
NDCG@10       | 0.15    | 0.48    | 0.62     | 0.78 ✅
AUC-ROC       | 0.50    | 0.68    | 0.76     | 0.87 ✅
```

---

## A/B Testing

### Experiment Design

**Control:** Current TalentGraph ranking
**Treatment:** Modified ranking (e.g., different weights)

**Metrics:**
- Time to hire (days)
- Offer acceptance rate
- Hire quality (6-month performance)
- Recruiter satisfaction

**Sample Size:** Minimum 100 candidates per group

### Implementation

```python
import random

def ab_test(candidates, gold_labels, treatment_fn):
    """Run A/B test with specified treatment"""
    control_ranking = generate_talentgraph_ranking(candidates)
    treatment_ranking = treatment_fn(candidates)
    
    control_metrics = compute_metrics(control_ranking, gold_labels)
    treatment_metrics = compute_metrics(treatment_ranking, gold_labels)
    
    return {
        "control": control_metrics,
        "treatment": treatment_metrics,
        "improvement": {
            k: treatment_metrics[k] - control_metrics[k]
            for k in control_metrics
        }
    }
```

---

## Interpretation Guide

### Good System Performance

✅ **Strong signs:**
- NDCG@10 > 0.75
- Precision@10 > 0.70
- MRR > 0.60
- AUC > 0.85

**Implication:** Ranking is high quality, recruiter can trust top-k.

### Moderate System Performance

⚠️ **Acceptable but improvable:**
- NDCG@10 0.60-0.75
- Precision@10 0.50-0.70
- MRR 0.40-0.60
- AUC 0.75-0.85

**Implication:** System helpful but needs tuning or more features.

### Poor System Performance

❌ **Unacceptable:**
- NDCG@10 < 0.60
- Precision@10 < 0.50
- MRR < 0.40
- AUC < 0.75

**Implication:** Rethink approach or gather more labeled data.

---

## Common Issues & Debugging

### Issue 1: Metrics are Good but Recruiter Feedback is Bad

**Possible causes:**
1. Gold labels are noisy
2. Recruiter has different preferences than labels
3. Top candidates are controversial

**Solutions:**
1. Review and improve gold labels
2. Gather recruiter feedback on top-k errors
3. A/B test explanation impact

### Issue 2: Metrics are Consistent but Unstable

**Possible causes:**
1. Gold labels are inconsistent
2. Feature extractors have high variance
3. Small test set

**Solutions:**
1. Increase test set size
2. Check reproducibility
3. Stabilize feature extraction

### Issue 3: One Metric is High, Others Low

**Possible causes:**
1. Different metrics capture different aspects
2. Ranking is good for top-k but bad for middle ranks
3. System overfits to one metric

**Solutions:**
1. Investigate specific failure cases
2. Look at ranking quality across all positions
3. Consider multi-objective optimization

---

## Results Template

Use this to document evaluation results:

```markdown
## Evaluation Results

**Gold Labels:** 500 candidates, manually annotated (3 tiers)

### Metrics Comparison

| Metric | Random | TF-IDF | Semantic | TalentGraph |
|--------|--------|--------|----------|------------|
| Precision@10 | 0.10 | 0.42 | 0.58 | 0.72 |
| MRR | 0.10 | 0.35 | 0.52 | 0.68 |
| NDCG@10 | 0.15 | 0.48 | 0.62 | 0.78 |
| AUC-ROC | 0.50 | 0.68 | 0.76 | 0.87 |

### Analysis

TalentGraph outperforms baselines across all metrics:
- +30% improvement over semantic similarity on NDCG@10
- +16% improvement over TF-IDF on Precision@10
- Stable performance across different candidate pools

### Key Success Factors

1. **Rule-based features** capture domain knowledge (retrieval, production, ownership)
2. **Semantic features** generalize to terminology variations
3. **Fuzzy logic** encodes business constraints (no pure research, need deployment)

### Areas for Improvement

1. Low performance on "borderline" candidates (score 45-65)
   - → Could benefit from LTR to tune boundary
   
2. Explainability sometimes insufficient
   - → Could add more granular signal phrases
   
3. Doesn't use multimodal data
   - → Could incorporate GitHub, publications, portfolio links
```

---

## Future Evaluation Work

### Short Term
- [ ] Collect gold labels for 100+ candidates
- [ ] Run recruiter blind study (compare with/without system)
- [ ] Track hiring outcomes (accepted, hired, successful)

### Medium Term
- [ ] Learn optimal weights using LTR (LightGBM)
- [ ] A/B test different feature combinations
- [ ] Measure recruiter time saved

### Long Term
- [ ] Track long-term hire success metrics
- [ ] Study retention, promotion, high performer identification
- [ ] Continuous learning from recruiter feedback

---

## References

- **Information Retrieval Evaluation:** [IR Metrics](https://en.wikipedia.org/wiki/Evaluation_measures_(information_retrieval))
- **NDCG:** [Järvelin & Kekäläinen (2002)](https://dl.acm.org/doi/10.1145/582415.582418)
- **Learning to Rank:** [MS LTR Dataset](https://www.microsoft.com/en-us/research/projects/letor/)
- **A/B Testing:** [A/B Testing Best Practices](https://exp-platform.com/)
