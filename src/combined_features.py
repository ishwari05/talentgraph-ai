from src.features import extract_features


def combine_features(rule_features, semantic_features):
    combined = rule_features.copy()

    combined["search_retrieval"] = max(
        rule_features["search_retrieval"],
        semantic_features["semantic_search_retrieval"]
    )

    combined["ranking_matching"] = max(
        rule_features["ranking_matching"],
        semantic_features["ranking_matching"]
    )

    combined["production_readiness"] = max(
        rule_features["production_readiness"],
        semantic_features["production_ml"]
    )

    combined["evaluation_maturity"] = max(
        rule_features["evaluation_maturity"],
        semantic_features["evaluation"]
    )

    combined["execution_ownership"] = max(
        rule_features["execution_ownership"],
        semantic_features["ownership"]
    )

    return combined