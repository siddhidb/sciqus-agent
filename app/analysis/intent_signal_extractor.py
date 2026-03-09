# # from collections import Counter
# # from app.analysis.intent_signals import INTENT_SIGNAL_MAP
# # from app.utils.text import normalize_text   # you already have normalize logic


# # def extract_intent_signals(tool_results: dict):
# #     """
# #     Uses extracted content to infer intent signals
# #     """

# #     text_blob = []

# #     for tool, payload in tool_results.items():
# #         for item in payload.get("results", []):
# #             for key in ["title", "snippet", "review", "pros", "cons"]:
# #                 if item.get(key):
# #                     text_blob.append(item[key])

# #     combined_text = " ".join(text_blob).lower()

# #     signals = []

# #     for signal_key, config in INTENT_SIGNAL_MAP.items():
# #         hits = sum(
# #             combined_text.count(k)
# #             for k in config["keywords"]
# #         )

# #         if hits >= 2:   # threshold to avoid noise
# #             signals.append({
# #                 "type": signal_key,
# #                 "label": config["label"],
# #                 "confidence": "High" if hits >= 5 else "Medium",
# #                 "evidence_hits": hits
# #             })

# #     return signals
# from collections import Counter
# from app.analysis.intent_signals import INTENT_SIGNAL_MAP
# from app.utils.text import normalize_text


# def extract_intent_signals(tool_results: dict):
#     """
#     Extracts high-level intent signals from aggregated tool content.
#     Signals are data-driven, deterministic, and explainable.
#     """

#     if not tool_results:
#         return []

#     # ----------------------------------
#     # 1️⃣ Collect normalized text evidence
#     # ----------------------------------
#     text_chunks = []

#     for tool, payload in tool_results.items():
#         results = payload.get("results", []) if isinstance(payload, dict) else []

#         for item in results:
#             for key in ("title", "snippet", "review", "pros", "cons"):
#                 value = item.get(key)
#                 if value:
#                     text_chunks.append(normalize_text(value))

#     if not text_chunks:
#         return []

#     combined_text = " ".join(text_chunks)
#     word_counts = Counter(combined_text.split())

#     # ----------------------------------
#     # 2️⃣ Detect intent signals
#     # ----------------------------------
#     signals = []

#     for signal_key, config in INTENT_SIGNAL_MAP.items():
#         keywords = config.get("keywords", [])
#         label = config.get("label", signal_key)

#         hits = sum(word_counts.get(k, 0) for k in keywords)

#         # Noise filter
#         if hits < 2:
#             continue

#         confidence = (
#             "High" if hits >= 6 else
#             "Medium" if hits >= 3 else
#             "Low"
#         )

#         signals.append({
#             "type": signal_key,
#             "label": label,
#             "confidence": confidence,
#             "evidence_hits": hits
#         })

#     # ----------------------------------
#     # 3️⃣ Sort signals by strength
#     # ----------------------------------
#     signals.sort(
#         key=lambda s: (
#             {"High": 3, "Medium": 2, "Low": 1}[s["confidence"]],
#             s["evidence_hits"]
#         ),
#         reverse=True
#     )

#     return signals
from collections import Counter
from app.analysis.intent_signals import INTENT_SIGNAL_MAP
from app.utils.text import normalize_text


def extract_intent_signals(tool_results: dict):
    """
    Extracts high-level business intent signals from ALL tool outputs.
    Deterministic, explainable, and tool-agnostic.
    """

    if not tool_results:
        return []

    # ----------------------------------
    # 1️⃣ Collect normalized evidence
    # ----------------------------------
    text_chunks = []

    for payload in tool_results.values():
        if not isinstance(payload, dict):
            continue

        results = payload.get("results", [])
        if not isinstance(results, list):
            continue

        for item in results:
            for key in (
                "title",
                "snippet",
                "summary",
                "description",
                "review",
                "pros",
                "cons"
            ):
                value = item.get(key)
                if isinstance(value, str) and value.strip():
                    text_chunks.append(normalize_text(value))

    if not text_chunks:
        return []

    combined_text = " ".join(text_chunks)

    # Word + phrase counts
    word_counts = Counter(combined_text.split())

    # ----------------------------------
    # 2️⃣ Detect intent signals
    # ----------------------------------
    signals = []

    for signal_key, config in INTENT_SIGNAL_MAP.items():
        keywords = config.get("keywords", [])
        label = config.get("label", signal_key)

        hits = 0
        for kw in keywords:
            if " " in kw:
                hits += combined_text.count(kw)
            else:
                hits += word_counts.get(kw, 0)

        if hits < 2:
            continue

        confidence = (
            "High" if hits >= 3 else
            "Medium" if hits >= 1 else
            "Low"
        )

        signals.append({
            "type": signal_key,
            "label": label,
            "confidence": confidence,
            "evidence_hits": hits
        })

    # ----------------------------------
    # 3️⃣ Sort by signal strength
    # ----------------------------------
    signals.sort(
        key=lambda s: (
            {"High": 2, "Medium": 1, "Low": 0}[s["confidence"]],
            s["evidence_hits"]
        ),
        reverse=True
    )

    return signals
