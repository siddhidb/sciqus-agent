# signals/service_probability_matrix.py

from signals.win_probability import compute_win_probability


# -------------------------------------------------
# SERVICE RELEVANCE
# -------------------------------------------------
def service_relevance(service, signals):
    """
    How relevant service is based on signals.
    Can be improved later with ML.
    """

    service = service.lower()

    if "automation" in service:
        return signals.get("engagement_level", 0.5)

    if "analytics" in service:
        return signals.get("market_momentum", 0.5)

    if "integration" in service:
        return signals.get("tech_maturity", 0.5)

    if "portal" in service:
        return signals.get("adoption_level", 0.5)

    if "ams" in service:
        return signals.get("crm_purchase_status", 0.5)

    return 0.5


# -------------------------------------------------
# SERVICE-WISE MATRIX
# -------------------------------------------------
def service_probability_matrix(
        merged_signals,
        features,
        all_services,
        bought_services,
        industry="default"
):

    all_s = set(s.lower() for s in all_services)
    bought_s = set(s.lower() for s in bought_services)

    missing = list(all_s - bought_s)

    if not all_services:
        return {}

    product_gap = len(missing) / len(all_services)

    matrix = {}

    for service in missing:

        relevance = service_relevance(service, merged_signals)

        ws = (
            product_gap
            * relevance
            * features.get("intent", 0.5)
            * features.get("trust", 0.5)
        )

        service_features = features.copy()
        service_features["ws"] = ws

        prob = compute_win_probability(service_features, industry)

        matrix[service] = {
            "whitespace": round(ws, 3),
            "probability": prob,
            "relevance": round(relevance, 3)
        }

    return matrix