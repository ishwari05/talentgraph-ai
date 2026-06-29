# Contributing to TalentGraph AI

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Assume good intentions
- Welcome different perspectives
- Report inappropriate behavior

## How to Contribute

### Reporting Bugs

Before creating a bug report, check the issue list to avoid duplicates.

**Bug report template:**
```
Title: Brief description of the issue

Environment:
- Python version: [e.g., 3.9]
- Operating system: [e.g., macOS]

Description:
Detailed description of the bug

Steps to reproduce:
1. ...
2. ...

Expected behavior:
What should happen

Actual behavior:
What actually happens

Additional context:
Any additional information (logs, screenshots, etc.)
```

### Suggesting Enhancements

**Feature request template:**
```
Title: Brief description of the feature

Motivation:
Why is this feature needed?

Proposed solution:
How should it work?

Alternative solutions:
Other approaches you've considered

Additional context:
Any relevant information
```

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/talentgraph-ai.git
   cd talentgraph-ai
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the code style (see below)
   - Add tests for new functionality
   - Update documentation as needed

4. **Run tests & quality checks**
   ```bash
   pytest tests/ -v
   black src/ tests/
   ruff check src/ tests/
   isort src/ tests/
   ```

5. **Commit with clear messages**
   ```bash
   git commit -m "feat: add new feature"
   git commit -m "fix: resolve issue X"
   git commit -m "docs: update README"
   ```

6. **Push and create pull request**
   ```bash
   git push origin feature/your-feature-name
   ```
   Open a PR on GitHub with a clear description

## Code Style

### Python Style Guide
- Follow [PEP 8](https://pep8.org/)
- Use [Black](https://github.com/psf/black) for formatting
- Use [Ruff](https://github.com/charliermarsh/ruff) for linting
- Use [isort](https://pycqa.github.io/isort/) for import sorting

### Docstrings
Use Google-style docstrings:
```python
def extract_features(candidate: Dict[str, Any]) -> Dict[str, float]:
    """Extract domain-specific features from candidate profile.
    
    Args:
        candidate: Candidate profile dictionary with keys:
            - candidate_id: Unique identifier
            - profile: Profile information (headline, summary, etc.)
            - career_history: List of past roles
            - skills: List of claimed skills
    
    Returns:
        Dictionary mapping feature names to values in [0, 1]:
        - search_retrieval: Evidence of semantic search expertise
        - production_readiness: Evidence of production deployment
        - ranking_matching: Evidence of ranking/recommendation systems
        - ... (other features)
    
    Example:
        >>> candidate = {"candidate_id": "c001", "profile": {...}, ...}
        >>> features = extract_features(candidate)
        >>> print(features["search_retrieval"])
        0.85
    """
```

### Type Hints
Use type hints for function signatures:
```python
from typing import Dict, List, Any, Optional, Tuple

def fuzzy_rank(
    features: Dict[str, float],
    levels: Dict[str, str]
) -> Tuple[float, str, List[str], float]:
    """Apply fuzzy logic ranking."""
    ...
```

## Testing

### Writing Tests
- Test in `tests/` directory
- Use pytest
- Aim for >80% coverage
- Test edge cases

**Test structure:**
```python
import pytest
from src.features import extract_features

class TestFeatureExtraction:
    """Test suite for feature extraction"""
    
    def test_extract_features_returns_dict(self):
        """Should return dictionary of features"""
        candidate = {...}
        result = extract_features(candidate)
        assert isinstance(result, dict)
    
    def test_search_retrieval_feature_value_range(self):
        """Should return feature values in [0, 1]"""
        candidate = {...}
        features = extract_features(candidate)
        assert 0 <= features["search_retrieval"] <= 1
    
    @pytest.mark.parametrize("text,expected", [
        ("built FAISS", True),
        ("no retrieval", False),
    ])
    def test_retrieval_detection(self, text, expected):
        """Should detect retrieval expertise"""
        ...
```

### Running Tests
```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_features.py -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test
pytest tests/test_features.py::TestFeatureExtraction::test_extract_features_returns_dict
```

## Documentation

### Updating Documentation
- Update docstrings when changing functions
- Update README for user-facing changes
- Update docs/ for architecture/design changes
- Use Markdown formatting

### Documentation Structure
```
docs/
├── ARCHITECTURE.md         # System design & data flow
├── FEATURE_ENGINEERING.md  # Feature design rationale
├── EXPLAINABILITY.md       # Explainability methodology
└── EVALUATION.md           # Metrics & evaluation
```

## Development Workflow

### Setup Development Environment
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install with dev dependencies
pip install -e ".[dev]"

# Install pre-commit hooks (optional)
pre-commit install
```

### Before Pushing
```bash
# Format code
black src/ tests/
isort src/ tests/

# Lint
ruff check src/ tests/

# Type check
mypy src/

# Test
pytest tests/ -v

# Check coverage
pytest tests/ --cov=src --cov-report=term-missing
```

## Commit Message Format

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>[optional scope]: <description>

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style (formatting, etc.)
- `refactor`: Code refactoring
- `perf`: Performance improvements
- `test`: Adding/updating tests
- `chore`: Build, dependencies, etc.

**Examples:**
```
feat: add support for custom embedding models
fix: resolve semantic similarity computation error
docs: improve architecture documentation
test: add coverage for edge cases
```

## Release Process

1. Update version in `pyproject.toml`
2. Update `CHANGELOG.md` with changes
3. Create git tag: `git tag v1.0.0`
4. Push tag: `git push origin v1.0.0`
5. GitHub Actions builds and publishes release

## Questions?

- Open an issue for bug reports
- Use discussions for questions
- Check existing documentation first

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- GitHub contributors page

Thank you for contributing! 🙏
