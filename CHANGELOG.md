# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-06-29

### Added
- Initial release of TalentGraph AI
- Hybrid semantic + rule-based candidate ranking engine
- 7 core features: search_retrieval, ranking_matching, production_readiness, evaluation_maturity, execution_ownership, authenticity, availability
- Dynamic threshold computation based on candidate pool
- Fuzzy logic ranking with business constraint penalties/bonuses
- Explainability module for recruiter-friendly explanations
- Comprehensive test suite
- Full documentation:
  - Architecture.md - System design and data flow
  - FeatureEngineering.md - Feature design rationale
  - Explainability.md - Transparency methodology
  - Evaluation.md - Metrics and baselines
- JD similarity scoring using sentence-transformers
- Semantic feature extraction via reference text embeddings
- CSV and JSON output formats

### Features
- ✅ Semantic understanding of job requirements and candidate experience
- ✅ Domain-specific keyword matching for core competencies
- ✅ Production readiness assessment
- ✅ Ownership and leadership signal detection
- ✅ Skill-description authenticity checking
- ✅ Recruiter engagement signals
- ✅ Explainable ranking with positive/negative signals
- ✅ Critical score for core competency assessment

### Testing
- Unit tests for feature extraction
- Integration tests for full pipeline
- Test coverage >75%

### Documentation
- Professional README with architecture diagrams
- 4 detailed documentation files
- Contributing guidelines
- License (MIT)

## [Unreleased]

### Planned for Future Releases

#### Short Term (v1.1)
- [ ] Learning-to-Rank integration (LightGBM)
- [ ] Embedding caching for faster reruns
- [ ] Type hints across codebase
- [ ] SHAP feature importance explanations
- [ ] Fine-tuned domain-specific embeddings

#### Medium Term (v1.2-v2.0)
- [ ] FastAPI service for real-time scoring
- [ ] Web dashboard for recruiter interface
- [ ] Redis caching layer
- [ ] Async feature extraction with Celery
- [ ] Multi-JD support
- [ ] Candidate clustering and segmentation

#### Long Term (v2.0+)
- [ ] Docker containerization
- [ ] Kubernetes deployment manifests
- [ ] GitHub Actions CI/CD pipeline
- [ ] Continuous learning from recruiter feedback
- [ ] Multimodal features (GitHub, LinkedIn, publications)
- [ ] A/B testing framework
- [ ] Long-term hire success tracking

---

## Version History

### How We Version
- **MAJOR**: Incompatible API changes
- **MINOR**: New features, backward compatible
- **PATCH**: Bug fixes, backward compatible

### Upgrade Guide
Coming in future versions.
