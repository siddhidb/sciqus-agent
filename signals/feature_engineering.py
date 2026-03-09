# signals/feature_engineering.py

def weighted_score(signals, weights):
    total = 0
    weight_sum = 0

    for name, w in weights.items():
        val = signals.get(name, 0.5)
        total += val * w
        weight_sum += abs(w)

    if weight_sum == 0:
        return 0.5

    return round(total / weight_sum, 3)


def compute_features(signals, formulas):
    """
    signals → normalized signals
    formulas → dynamic weights
    """

    features = {}

    for feature, weights in formulas.items():
        features[feature] = weighted_score(signals, weights)

    return features



    