# # signals/signal_normalizer.py

# NORMALIZATION_MAP = {
#     "VERY HIGH": 1.0,
#     "HIGH": 0.8,
#     "MEDIUM": 0.5,
#     "MODERATE": 0.5,
#     "LOW": 0.2,
#     "NONE": 0.0,
#     "UNKNOWN": 0.0,
#     "POSITIVE": 0.7,
#     "NEGATIVE": 0.3,
#     "STABLE": 0.6,
#     "IMPROVING": 0.8,
#     "DECLINING": 0.2
# }


# def extract_label(value):
#     """Find category label inside any structure"""

#     if isinstance(value, str):
#         return value

#     if isinstance(value, dict):
#         for key in ["category", "level", "label", "status"]:
#             if key in value:
#                 return value[key]

#     return "UNKNOWN"


# def normalize_value(value):
#     label = extract_label(value)
#     label = str(label).strip().upper()
#     return NORMALIZATION_MAP.get(label, 0.0)


# def normalize_signals(signal_dict):

#     normalized = {}

#     for key, val in signal_dict.items():
#         normalized[key] = normalize_value(val)

#     return normalized

NORMALIZATION_MAP = {
    "VERY HIGH": "HIGH",
    "HIGH": "HIGH",
    "MEDIUM": "MEDIUM",
    "MODERATE": "MEDIUM",
    "LOW": "LOW",
    "NONE": "LOW",
    "UNKNOWN": "UNKNOWN",

    "POSITIVE": "POSITIVE",
    "NEGATIVE": "NEGATIVE",
    "NEUTRAL": "MEDIUM",

    "IMPROVING": "HIGH",
    "DECLINING": "LOW",
    "STABLE": "MEDIUM"
}


def extract_label(value):
    """Extract label from different structures"""

    if isinstance(value, str):
        return value

    if isinstance(value, dict):
        for key in ["label", "category", "status", "level"]:
            if key in value:
                return value[key]

    return "UNKNOWN"


def normalize_value(value):

    label = extract_label(value)
    label = str(label).strip().upper()

    return NORMALIZATION_MAP.get(label, "UNKNOWN")


def normalize_signals(signal_dict):

    normalized = {}

    for key, val in signal_dict.items():
        normalized[key] = normalize_value(val)

    return normalized