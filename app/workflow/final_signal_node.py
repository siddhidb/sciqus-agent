from signals.final_signal_mapper import map_external_to_internal


def final_signal_node(state):

    external_signals = state["external_signals"]

    final_output = map_external_to_internal(external_signals)

    return {"final_output": final_output}