# from signals.signal_normalizer import normalize_signals

# DEFAULT_SIGNALS = {
#     "hiring_signal": "UNKNOWN",
#     "expansion_signal": "UNKNOWN",
#     "news_sentiment": "UNKNOWN",
#     "tech_maturity": "UNKNOWN",
#     "developer_sentiment": "UNKNOWN",
#     "funding_signal": "UNKNOWN",
#     "market_momentum": "UNKNOWN",
# }

# def signal_mapper_node(state):

#     structured = state["structured_signals"]

#     signals = {**DEFAULT_SIGNALS, **structured}

#     normalized = normalize_signals(signals)

#     return {
#         "final_output": {
#             "signals": normalized
#         }
#     }


from signals.final_signal_mapper import map_external_to_internal


def signal_mapper_node(state):

    structured = state.get("structured_signals", {})
    evidence = state.get("evidence", {})

    result = map_external_to_internal(structured, evidence)

    return result