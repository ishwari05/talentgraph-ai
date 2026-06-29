# Feature Design: Fuzzy Recruiter Ranker

## Goal

Rank candidates for the Senior AI Engineer role by modeling recruiter-style reasoning instead of simple keyword matching.

## Fuzzy Inputs

| Fuzzy Input                  | Dataset Fields Used                                     | Why It Matters                                                    |
| ---------------------------- | ------------------------------------------------------- | ----------------------------------------------------------------- |
| Search & Retrieval Expertise | profile.summary, skills, career_history.description     | Core requirement of JD: retrieval, ranking, matching, embeddings  |
| Production Readiness         | career_history.description, profile.years_of_experience | JD rejects research-only candidates without deployment experience |
| Evaluation Maturity          | career_history.description, profile.summary             | JD needs NDCG, MRR, MAP, A/B testing, feedback loops              |
| Execution & Ownership        | career_history.title, career_history.description        | Founding team role needs builder mindset and ownership            |
| Authenticity                 | skills vs career_history.description                    | Detects keyword stuffers and honeypots                            |
| Availability                 | redrob_signals                                          | Candidate must be reachable and active                            |

## Evidence Phrases

### Search & Retrieval Expertise

- retrieval
- semantic search
- vector search
- embeddings
- ranking
- recommender system
- recommendation engine
- matching system
- search relevance
- FAISS
- Milvus
- Pinecone
- Weaviate
- Qdrant
- Elasticsearch

### Production Readiness

- production
- deployed
- real users
- scalable
- latency
- monitoring
- inference
- pipeline
- uptime
- on-call

### Evaluation Maturity

- NDCG
- MRR
- MAP
- A/B testing
- offline benchmark
- evaluation framework
- feedback loop
- ranking metrics

### Execution & Ownership

- owned
- led
- designed
- built from scratch
- launched
- shipped
- founding
- 0 to 1

## Authenticity Logic

Compare AI/ML skills claimed in the skills section with actual evidence in career history.

Example:

High authenticity:

- Skill says embeddings
- Career history says built semantic search system

Low authenticity:

- Skill says RAG, LLM, embeddings
- Career history only shows frontend or marketing work

## Availability Logic

Use Redrob signals:

- open_to_work_flag
- last_active_date
- recruiter_response_rate
- saved_by_recruiters_30d
- github_activity_score
- interview_completion_rate

## Final Fuzzy Logic Idea

Candidates are not simply fit or not fit.

They can be:

- Excellent fit
- Strong fit
- Possible fit
- Weak fit
- Reject

The fuzzy layer converts the six input dimensions into a final recruiter fit score from 0 to 100.

## Fixes Added After Review

### 1. Keyword Density Vulnerability

The system will not rely only on exact keyword matching.

Each fuzzy input will use evidence groups:

- Direct evidence
- Related evidence
- Tool evidence
- Career-history evidence

Example:

"Built a matching engine using dense vector indexes"

should still increase Search & Retrieval Expertise even if it does not mention "vector search" directly.

### 2. Negative Signals

The system will explicitly detect JD red flags:

- Consulting-only career
- Research-only profile
- AI keyword stuffing
- LangChain/OpenAI wrapper-only experience
- Inactive candidate
- Low recruiter response rate

These signals will not automatically reject a candidate, but they will reduce the final fit confidence.

### 3. Fuzzy Rules Instead of Random Weights

The fuzzy layer will avoid arbitrary scoring like `score += 25`.

Instead it will use interpretable rules:

- IF Search/Retrieval is High AND Production is High AND Authenticity is High → Excellent Fit
- IF Search/Retrieval is Medium AND Production is High AND Ownership is High → Strong Hidden Gem
- IF AI Claims are High BUT Authenticity is Low → Weak Fit
- IF Consulting-Only Career is True → Reduce fit level
- IF Availability is Low → Reduce confidence
