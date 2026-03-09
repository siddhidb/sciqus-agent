import math
from signals.expert_weight_engine import load_expert_weights


def compute_win_probability(features, industry="default"):

    weights = load_expert_weights(industry)

    z = 0
    for name, value in features.items():
        w = weights.get(name, 1.0)
        z += w * value

    # base bias
    z -= 1.0

    prob = 1 / (1 + math.exp(-z))
    return round(prob, 3)