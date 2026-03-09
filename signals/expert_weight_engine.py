import json
import os


CONFIG_PATH = "config/expert_weights.json"


def load_expert_weights(industry="default"):

    if not os.path.exists(CONFIG_PATH):
        raise FileNotFoundError("expert_weights.json not found")

    with open(CONFIG_PATH, "r") as f:
        data = json.load(f)

    if industry in data:
        return data[industry]

    return data["default"]