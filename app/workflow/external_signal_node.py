from signals.external_signal_llm import extract_external_signals_llm


def external_signal_node(state):

    company = state["company"]
    structured_data = state["structured_data"]

    external_signals = extract_external_signals_llm(company, structured_data)

    return {"external_signals": external_signals}