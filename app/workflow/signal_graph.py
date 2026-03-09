from typing import TypedDict, Dict, Any
from langgraph.graph import StateGraph, END

from app.workflow.supervisor_node import supervisor_node
from app.workflow.tools_parallel_node import tools_parallel_node
from app.workflow.evidence_aggregator_node import evidence_aggregator_node
from app.workflow.langextract_node import langextract_node
from app.workflow.signal_mapper_node import signal_mapper_node


class AgentState(TypedDict, total=False):
    company: str
    company_url: str
    tool_results: Dict[str, Any]
    evidence: Dict[str, Any]
    structured_signals: Dict[str, Any]
    signals: Dict[str, Any]
    final_output: Dict[str, Any]

def build_signal_graph():

    graph = StateGraph(AgentState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("tools_parallel", tools_parallel_node)
    graph.add_node("evidence_aggregator", evidence_aggregator_node)
    graph.add_node("langextract", langextract_node)
    graph.add_node("signal_mapper", signal_mapper_node)

    graph.set_entry_point("supervisor")

    graph.add_edge("supervisor", "tools_parallel")
    graph.add_edge("tools_parallel", "evidence_aggregator")
    graph.add_edge("evidence_aggregator", "langextract")
    graph.add_edge("langextract", "signal_mapper")
    graph.add_edge("signal_mapper", END)

    return graph.compile()