# TalentGraph AI: Intelligent Candidate Ranking Engine

> A production-quality ML systems project that ranks AI engineering candidates using hybrid semantic + rule-based reasoning.
> Built for the Redrob AI Candidate Discovery Challenge.

[![Python 3.9+](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: Black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

---

## 📋 Project Overview

### The Problem: Why Keyword Matching Isn't Enough

Traditional recruiting relies on **keyword matching**—searching for exact skill names in resumes. This approach:

- ❌ Misses candidates with equivalent experience using different terminology
- ❌ Can't distinguish between "1 year of production ML vs. 5 years"
- ❌ Fails to assess true role fit (consulting experience ≠ product experience)
- ❌ Can't identify candidates hiding expertise in descriptions vs. skill tags
- ❌ Lacks explainability for hiring decisions

### The Solution: Semantic + Fuzzy Reasoning

TalentGraph AI combines three paradigms:

1. **Semantic Understanding** — Uses transformer embeddings (sentence-transformers) to find semantically similar experience
2. **Rule-Based Feature Engineering** — Extracts domain-specific signals (production experience, ownership, evaluation expertise)
3. **Fuzzy Logic Ranking** — Applies recruiter-like heuristics to balance multiple dimensions

**Result:** Matches candidates who truly understand search/ranking/retrieval systems while accounting for business context.

---

## 🏗️ System Architecture

### High-Level Pipeline

```mermaid
flowchart TD
    A["🏢 Job Description"] --> B["📝 JD Text Processing"]
    C["👥 Candidate Profiles"] --> D["⚙️ Feature Extraction"]
    
    B --> E["🧠 JD Embedding"]
    D --> F["📊 Rule Features"]
    D --> G["🔍 Semantic Features"]
    D --> H["📈 JD Similarity"]
    
    F --> I["🔗 Combined Features"]
    G --> I
    H --> I
    
    I --> J["📋 Dynamic Thresholds"]
    I --> K["🎯 Fuzzy Ranking"]
    J --> K
    
    K --> L["⭐ Ranked Candidates"]
    I --> M["💡 Explainability"]
    L --> M
    
    M --> N["📤 Output"]
    style A fill:#e1f5ff
    style C fill:#e1f5ff
    style L fill:#c8e6c9
    style N fill:#c8e6c9
```

### Component Architecture

```mermaid
graph LR
    subgraph Input["Input"]
        JD["Job Description"]
        Candidates["Candidate Profiles"]
    end
    
    subgraph FeatureEng["Feature Engineering"]
        Rules["Rule-Based<br/>Feature Extraction"]
        Semantic["Semantic<br/>Embeddings"]
        JDSim["JD Similarity<br/>Scoring"]
    end
    
    subgraph Ranking["Ranking Engine"]
        Thresholds["Dynamic<br/>Thresholds"]
        Fuzzy["Fuzzy Logic<br/>Ranker"]
    end
    
    subgraph Output["Output & Explainability"]
        Results["Ranked<br/>Candidates"]
        Explain["Explanation<br/>JSON"]
    end
    
    JD --> JDSim
    Candidates --> Rules
    Candidates --> Semantic
    Candidates --> JDSim
    
    Rules --> Thresholds
    Semantic --> Thresholds
    JDSim --> Thresholds
    
    Thresholds --> Fuzzy
    Rules --> Fuzzy
    Semantic --> Fuzzy
    JDSim --> Fuzzy
    
    Fuzzy --> Results
    Fuzzy --> Explain
    
    style FeatureEng fill:#fff9c4
    style Ranking fill:#f8bbd0
    style Output fill:#c8e6c9
```

---

## 🔄 Data Processing Pipeline

```mermaid
sequenceDiagram
    participant JD as Job Description
    participant Loader as Data Loader
    participant Features as Feature Extractor
    participant Semantic as Semantic Engine
    participant Ranker as Fuzzy Ranker
    participant Explain as Explainability
    
    JD->>Loader: Load JD text
    Loader->>Features: Parse candidates
    
    par Feature Engineering
        Features->>Features: Rule-based features<br/>(keywords, experience)
        Features->>Semantic: Extract semantic<br/>embeddings
        Loader->>Semantic: JD embedding
    and
        Loader->>Loader: Compute thresholds
    end
    
    Semantic->>Ranker: Combined features
    Loader->>Ranker: Thresholds
    Ranker->>Ranker: Apply fuzzy logic
    
    Ranker->>Explain: Score & reasoning
    Explain->>Explain: Generate signals
    Explain-->>Explain: Output JSON
```

---

## ⚡ Processing Stages

### Stage 1: Data Loading
- **Input:** Job description (TXT) + Candidate profiles (JSONL)
- **Process:** Parse JD text, load candidate data
- **Output:** Structured JD and candidate objects

### Stage 2: Rule-Based Feature Extraction
Extracts hand-crafted domain-specific features:

| Feature | Purpose | Examples |
|---------|---------|----------|
| `search_retrieval` | Core domain expertise | "semantic search", "vector DB", "FAISS" |
| `ranking_matching` | Matching system expertise | "ranking algorithms", "recommendation" |
| `production_readiness` | Deployment experience | "production", "scaled to N users", "latency" |
| `evaluation_maturity` | Evaluation expertise | "NDCG", "MRR", "offline evaluation" |
| `execution_ownership` | Ownership & leadership | "led", "owned", "architected", "shipped" |
| `authenticity` | Skill consistency | skill tags match descriptions |
| `availability` | Recruiter engagement | activity signals |

### Stage 3: Semantic Feature Engineering
Uses [sentence-transformers](https://www.sbert.net/) (`all-MiniLM-L6-v2`) to compute **semantic similarity** across dimensions:

```python
Reference dimensions:
- "semantic_search_retrieval" → similarity to embedding/retrieval context
- "ranking_matching" → similarity to ranking system context
- "production_ml" → similarity to production deployment context
- "evaluation" → similarity to evaluation framework context
- "ownership" → similarity to ownership/leadership context
```

**Why semantic features matter:**
- A candidate who built "vector similarity search" matches "embeddings" even with different terminology
- Captures latent expertise that keyword matching misses
- Normalizes resume writing differences

### Stage 4: JD Similarity Scoring
Computes **cosine similarity** between:
- Full JD document (job requirements + context)
- Each candidate's career text (profile + history + skills)

Returns normalized scores [0, 1] per candidate.

### Stage 5: Feature Combination
Merges all feature sources into unified representation:
```python
combined_features = {
    "rule_features": {...},           # From Stage 2
    "semantic_features": {...},       # From Stage 3
    "jd_match": float                 # From Stage 4
}
```

### Stage 6: Dynamic Threshold Computation
Learns **percentile-based thresholds** from candidate feature distributions:

```python
thresholds = {
    "search_retrieval": {
        "low": 25th_percentile,
        "high": 75th_percentile
    },
    # ... for all 7 dimensions
}
```

Enables ranking relative to applicant pool (not fixed cutoffs).

### Stage 7: Fuzzy Logic Ranking
Applies **multi-dimensional fuzzy reasoning** to assign:

1. **Base Score** — Weighted combination of all features (0-100)
   ```
   score = Σ(feature_i × weight_i) × 100
   ```

2. **Penalty Logic** — Applies recruiter heuristics:
   - Missing critical skills (retrieval/ranking/production) → -25 points
   - Consulting-only background → -20 points
   - Low authenticity → -15 points

3. **Bonus Logic** — Rewards strong signals:
   - High critical skills + high authenticity + high availability → +10 points

4. **Label Assignment** — Bins score into categories:
   ```
   score ≥ 85 → "excellent"   (Top tier)
   score ≥ 70 → "strong"      (Good fit)
   score ≥ 55 → "possible"    (Could work)
   score ≥ 35 → "weak"        (Questionable)
   score < 35 → "reject"      (Not a match)
   ```

### Stage 8: Explainability
Generates **recruiter-friendly JSON explanations** for every candidate:

```json
{
  "candidate_id": "c123",
  "final_score": 76.5,
  "label": "strong",
  "positive_signals": [
    "Strong retrieval experience",
    "Production deployment evidence",
    "High JD similarity"
  ],
  "negative_signals": [
    "Limited ownership experience"
  ],
  "critical_score": 0.68
}
```

**Key insight:** Explanations build trust in the ranking algorithm by surfacing the "why" behind each decision.

---

## 📊 Feature Engineering Details

### Search & Retrieval Expertise (`search_retrieval`)

**Why:** Core requirement of the Senior AI Engineer role

**Evidence Phrases:**
- Direct: `retrieval`, `semantic search`, `vector search`, `embeddings`, `hybrid search`
- Related: `matching engine`, `recommender system`, `candidate search`, `nearest neighbor`, `ann search`
- Tools: `faiss`, `milvus`, `pinecone`, `weaviate`, `qdrant`, `elasticsearch`, `sentence-transformers`

**Scoring:**
```
direct_match → +3 points
related_match → +2 points
tool_match → +2 points
normalized to [0, 1]
```

### Production Readiness (`production_readiness`)

**Why:** JD explicitly rejects "research-only" candidates

**Evidence Phrases:**
- `production`, `deployed`, `real users`, `scalable`, `latency`
- `monitoring`, `inference`, `pipeline`, `uptime`, `on-call`

**Indicator:** Years of experience correlated with production maturity

### Evaluation Maturity (`evaluation_maturity`)

**Why:** Role requires designing ranking evaluation frameworks

**Evidence Phrases:**
- `NDCG`, `MRR`, `MAP`, `offline evaluation`, `A/B testing`
- `quality metrics`, `feedback loops`, `ranking evaluation`

### Execution & Ownership (`execution_ownership`)

**Why:** Founding team role needs builders, not individual contributors

**Indicators:**
- Founder/Co-founder titles
- Leadership verbs: `led`, `owned`, `architected`, `shipped`
- Cross-functional collaboration signals

### Authenticity (`authenticity`)

**Why:** Detects resume padding and inconsistencies

**Logic:**
- Skill tags must correlate with career descriptions
- If claims "expert in X" but never mentions in description → lower authenticity
- Misalignment detection improves ranking quality

### Availability (`availability`)

**Why:** Passive candidates need engagement signals

**Signals:**
- Redrob platform activity metrics
- Responsiveness to recruiter outreach
- Profile recency

---

## 🎨 Explainability: Building Trust

The ranking algorithm isn't a black box. Every candidate receives a **structured explanation** showing:

### Positive Signals
Generated when candidate has strong evidence in key dimensions:
- "Strong retrieval experience" → found mentions of semantic/vector search
- "Production deployment evidence" → mentions scaling, latency, real users
- "High JD similarity" → semantic match to job description
- "High recruiter engagement" → activity signals on platform

### Negative Signals
Generated when candidate lacks critical dimensions:
- "Weak retrieval evidence" → no mentions of embeddings/search systems
- "Low authenticity" → skill/description mismatch detected
- "Limited ownership" → mostly IC roles, no leadership
- "Consulting-only background" → TCS/Infosys/Wipro, no product companies

### Critical Score
Average of three critical dimensions (retrieval + ranking + production):
```python
critical_score = (search_retrieval + ranking_matching + production_readiness) / 3
```

If critical_score < 0.4 → likely to be ranked lower regardless of other factors.

---

## 📈 Evaluation Metrics

### Current Implementation
The ranking system uses **relative ranking** within applicant pool rather than absolute cutoffs.

**Key Metrics (if gold labels available):**

| Metric | Formula | Interpretation |
|--------|---------|-----------------|
| **Precision@10** | Relevant in top 10 / 10 | Are top 10 candidates good? |
| **MRR** | 1 / (rank of 1st relevant) | How fast do we find first good match? |
| **NDCG@10** | Discounted cumulative gain | Quality of ranking order considering position |
| **AUC-ROC** | Area under ROC curve | Overall ranking discrimination ability |

### Baseline Comparison

**TF-IDF Baseline:**
- Bag-of-words matching with term frequency
- Simple keyword matching without semantic understanding
- No domain knowledge incorporated

**TalentGraph Hybrid Ranker:**
- ✅ Semantic embeddings capture terminology variations
- ✅ Rule-based features incorporate domain knowledge
- ✅ Fuzzy logic enables nuanced decision making
- ✅ Explainability provides transparency

---

## 📁 Folder Structure

```
talentgraph-ai/
│
├── README.md                    # This file
├── LICENSE                      # MIT License
├── requirements.txt             # Python dependencies
├── pyproject.toml              # Modern Python packaging
├── config.py                   # Global configuration
│
├── src/                        # Core package
│   ├── __init__.py
│   ├── combined_features.py    # Merge all feature sources
│   ├── explainability.py       # Generate explanations
│   ├── features.py             # Rule-based feature extraction
│   ├── fuzzy_ranker.py         # Fuzzy logic ranking engine
│   ├── jd_similarity.py        # JD semantic similarity
│   ├── load_data.py            # Load candidate data
│   ├── preprocess.py           # Text preprocessing utilities
│   ├── read_jd.py              # Load & parse job description
│   ├── semantic_features.py    # Semantic embedding features
│   └── thresholds.py           # Dynamic threshold computation
│
├── main.py                     # Entry point: full ranking pipeline
│
├── scripts/                    # Utility scripts
│   ├── __init__.py
│   ├── evaluate.py             # Evaluation against gold labels
│   └── inspect_top_candidate.py # Debug candidate rankings
│
├── tests/                      # Test suite
│   ├── __init__.py
│   ├── conftest.py             # Pytest fixtures
│   ├── test_combined_features.py
│   ├── test_embeddings.py
│   ├── test_features.py
│   ├── test_fuzzy_rank.py
│   ├── test_jd_similarity.py
│   ├── test_load.py
│   ├── test_semantic_features.py
│   └── test_thresholds.py
│
├── data/                       # Data files
│   ├── [PUB] India_runs_data_and_ai_challenge/
│   │   └── India_runs_data_and_ai_challenge/
│   │       ├── candidates.jsonl        # 2000+ candidate profiles
│   │       ├── candidate_schema.json   # Data schema
│   │       └── sample_candidates.json
│   │
│   ├── jd/
│   │   └── redrob_ai_engineer.txt      # Target job description
│   │
│   └── gold_labels.csv                 # Ground truth (if available)
│
├── outputs/                    # Generated results
│   ├── candidate_explanations.json     # Explainability payloads
│   └── ranked_candidates.csv           # Final ranking
│
├── docs/                       # Extended documentation
│   ├── ARCHITECTURE.md         # System design deep dive
│   ├── FEATURE_ENGINEERING.md  # Feature design rationale
│   ├── EXPLAINABILITY.md       # Explainability methodology
│   └── EVALUATION.md           # Evaluation frameworks
│
└── assets/                     # Diagrams & visualizations
    └── diagrams/               # Mermaid diagrams
```

---

## 🚀 Installation

### Requirements
- Python 3.9+
- pip or conda

### Quick Start

```bash
# Clone repository
git clone https://github.com/yourusername/talentgraph-ai.git
cd talentgraph-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Development Setup

```bash
# Install with dev dependencies
pip install -r requirements.txt

# Install pre-commit hooks (optional)
pre-commit install

# Run tests
pytest tests/ -v

# Check code quality
black --check src/ tests/
ruff check src/ tests/
```

---

## 💻 Usage

### Basic Ranking Pipeline

```bash
# Rank all candidates for default JD (redrob_ai_engineer.txt)
python main.py

# Rank for custom job description
python main.py --jd data/jd/custom_role.txt
```

### Output Files

**1. `outputs/ranked_candidates.csv`**
```csv
candidate_id,score,label
c001,92.3,excellent
c002,75.8,strong
c003,62.1,possible
...
```

**2. `outputs/candidate_explanations.json`**
```json
[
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
    "critical_score": 0.85
  },
  ...
]
```

### Development Scripts

```bash
# Inspect candidate features
python scripts/inspect_top_candidate.py --candidate_id c001

# Evaluate against gold labels (if available)
python scripts/evaluate.py --gold_labels data/gold_labels.csv
```

### Programmatic Usage

```python
from src.load_data import load_candidates
from src.features import extract_features
from src.semantic_features import compute_semantic_features
from src.fuzzy_ranker import fuzzy_rank

# Load candidates
candidates = load_candidates("data/candidates.jsonl")

# Extract features
rule_features = [extract_features(c) for c in candidates]
semantic_features = compute_semantic_features(candidates)

# Rank
results = []
for cand, rule_feat, sem_feat in zip(candidates, rule_features, semantic_features):
    combined = {**rule_feat, **sem_feat}
    score, label, _, _ = fuzzy_rank(combined, {})
    results.append({
        "candidate_id": cand["candidate_id"],
        "score": score,
        "label": label
    })

# Sort by score
results.sort(key=lambda x: x["score"], reverse=True)
```

---

## 📊 Example Results

### Top Candidates

```
Rank 1: c001 (Score: 92.3 | Label: "excellent")
├─ Semantic Retrieval Score: 0.92
├─ Production Experience: YES
├─ Evaluation Framework Knowledge: STRONG
└─ Ownership: Led retrieval system team of 5

Rank 2: c042 (Score: 78.5 | Label: "strong")
├─ Semantic Retrieval Score: 0.81
├─ Production Experience: YES
├─ Evaluation Framework Knowledge: MEDIUM
└─ Ownership: IC Engineer at recommendation team
```

### Explainability Example

```json
{
  "candidate_id": "c001",
  "final_score": 92.3,
  "label": "excellent",
  "positive_signals": [
    "Strong retrieval experience",
    "Production deployment evidence",
    "High JD similarity",
    "Strong ownership",
    "High recruiter engagement"
  ],
  "negative_signals": [],
  "critical_score": 0.88
}
```

---

## 🔍 How It Compares to Baselines

| Approach | Advantages | Disadvantages |
|----------|-----------|-----------------|
| **Keyword Matching** | Simple, fast | Misses terminology variations; no semantic understanding |
| **TF-IDF** | Accounts for term importance | Still bag-of-words; can't understand meaning |
| **Pure ML (LTR)** | Theoretically optimal | Requires labeled training data; black box; slow to train |
| **TalentGraph (Hybrid)** | ✅ Semantic + rules ✅ Domain knowledge ✅ Explainable ✅ No labels needed | ⚠️ Hand-crafted features; local optimization |

---

## 🚧 Future Work

### Short Term
- [ ] Add **Fuzzy C-Means clustering** for candidate segmentation
- [ ] Implement **SHAP explainability** for feature importance
- [ ] Create **web dashboard** for recruiter interface
- [ ] Build **unit test suite** with 80%+ coverage

### Medium Term
- [ ] **Learning-to-Rank (LTR)** pipeline with LightGBM:
  - Use current ranking as weak labels
  - Train on feature vectors
  - Improve beyond fuzzy heuristics
- [ ] **FastAPI service** for real-time candidate scoring
- [ ] **Docker containerization** for deployment
- [ ] **CI/CD pipeline** with GitHub Actions

### Long Term
- [ ] **Multi-JD ranking** - score candidates against multiple roles
- [ ] **Embeddings fine-tuning** on domain-specific data
- [ ] **Feedback loop system** - improve from recruiter annotations
- [ ] **Web UI** - interactive candidate exploration
- [ ] **Kubernetes deployment** - scalable cloud infrastructure

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_features.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html
```

Test categories:
- **Unit tests:** Individual feature extractors
- **Integration tests:** Full pipeline on sample data
- **Regression tests:** Consistency against gold labels (if available)

---

## 📖 Documentation

Full technical documentation in `docs/`:
- [**ARCHITECTURE.md**](docs/ARCHITECTURE.md) — System design deep dive
- [**FEATURE_ENGINEERING.md**](docs/FEATURE_ENGINEERING.md) — Feature design rationale
- [**EXPLAINABILITY.md**](docs/EXPLAINABILITY.md) — Explainability methodology
- [**EVALUATION.md**](docs/EVALUATION.md) — Evaluation framework details

---

## 🤝 Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

Key areas for contribution:
- 🐛 Bug fixes
- 📚 Documentation improvements
- ✨ New features (within scope of ranking algorithm)
- 🧪 Additional test coverage
- 📊 Evaluation metrics

---

## 📜 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 👤 About

Built as a demonstration of production-quality ML systems engineering:
- ✅ Modular architecture
- ✅ Semantic + symbolic reasoning
- ✅ Explainability-first design
- ✅ Professional code organization
- ✅ Comprehensive documentation

---

## 🔗 Resources

- [Sentence Transformers](https://www.sbert.net/) - Semantic embedding models
- [Scikit-learn](https://scikit-learn.org/) - ML utilities
- [Fuzzy Logic in Python](https://pythonhosted.org/scikit-fuzzy/)
- [Redrob Challenge](https://www.redrob.com) - Original competition

---

**Questions?** Open an issue or reach out!
