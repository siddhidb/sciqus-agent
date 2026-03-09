

from langgraph.graph import StateGraph
from app.graphs.state import SciqusState

from app.agents.google_agent import fetch_google_company_info, google_agent
from app.agents.job_agent import job_agent
from app.agents.news_agent import news_agent
from app.agents.glassdoor_agent import glassdoor_agent
from app.agents.analysis_agent import analysis_agent
from app.agents.confidence_agent import confidence_agent


def build_graph():
    graph = StateGraph(SciqusState)

    # Nodes
    graph.add_node("google", google_agent)
    graph.add_node("jobs", job_agent)
    graph.add_node("news", news_agent)
    graph.add_node("glassdoor", glassdoor_agent)
    graph.add_node("analysis", analysis_agent)
    graph.add_node("confidence", confidence_agent)

    # Entry
    graph.set_entry_point("google")

    # Linear flow
    graph.add_edge("google", "jobs")
    graph.add_edge("jobs", "news")
    graph.add_edge("news", "glassdoor")
    graph.add_edge("glassdoor", "analysis")
    graph.add_edge("analysis", "confidence")

    graph.set_finish_point("confidence")

    return graph.compile()
