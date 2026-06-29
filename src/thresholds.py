import numpy as np


FUZZY_FEATURES = [
    "search_retrieval",
    "ranking_matching",
    "production_readiness",
    "evaluation_maturity",
    "execution_ownership",
    "experience_fit",
    "availability",
    "authenticity",
    "role_relevance",
]


def compute_thresholds(feature_rows):
    thresholds = {}

    for feature in FUZZY_FEATURES:
        values = [row[feature] for row in feature_rows]
        non_zero_values = [v for v in values if v > 0]

        # Sparse feature: calculate boundaries only from candidates
        # who actually have some evidence.
        if len(non_zero_values) >= 10:
            thresholds[feature] = {
                "low": float(np.percentile(non_zero_values, 33)),
                "high": float(np.percentile(non_zero_values, 66)),
                "sparse": True,
            }
        else:
            thresholds[feature] = {
                "low": float(np.percentile(values, 33)),
                "high": float(np.percentile(values, 66)),
                "sparse": False,
            }

    return thresholds


def dynamic_level(value, boundary):
    low = boundary["low"]
    high = boundary["high"]

    # Sparse feature case: most values are zero
    if low == 0 and high == 0:
        if value == 0:
            return "low"
        elif value < 0.4:
            return "medium"
        return "high"

    # Flat feature case
    if low == high:
        if value < low:
            return "low"
        elif value == low:
            return "medium"
        return "high"

    if value < low:
        return "low"
    elif value < high:
        return "medium"
    return "high"


def get_dynamic_levels(features, thresholds):
    levels = {}

    for feature in FUZZY_FEATURES:
        levels[feature] = dynamic_level(features[feature], thresholds[feature])

    return levels