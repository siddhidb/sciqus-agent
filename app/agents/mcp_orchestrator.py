
from app.agents.unified_agent import unified_agent
from app.mcp_client.mcp_client import call_mcp_tool
from app.utils.logger import log
from app.evaluation.metrics import metrics_store
from app.agents.confidence_agent import confidence_scoring_agent
from app.tools.company_scraper_tool import company_scraper_tool

def run_agentic_flow(query, serpapi_key, gemini_api_key, run_id):

    metrics_store.start_run(run_id)
    log("SYSTEM", "Agent flow started", run_id)

    decision = unified_agent(query, gemini_api_key, run_id)
    company = decision.get("company")

    log("AGENT", f"Company identified: {company}", run_id)

    tool_results = {}

    for tool in decision.get("tools", []):
        try:
            log("MCP", f"Fetching {tool}", run_id)

            # if tool == "expansion_signal":
            #     raw = call_mcp_tool(
            #         tool_name="expansion_signal",
            #         company=company,
            #         url=f"https://{company.lower().replace(' ', '')}.com/careers",
            #         page_type="careers"
            #     )
            if tool == "expansion_signal":
                raw = company_scraper_tool(
                    company_url=f"https://{company.lower().replace(' ', '')}.com"
                )

                tool_results[tool] = {
                    "results": raw.get("results", [])
                }

            else:
                raw = call_mcp_tool(
                    tool_name=tool,
                    company=company,
                    serpapi_key=serpapi_key
                )

            tool_results[tool] = {
                "results": raw if isinstance(raw, list) else raw.get("results", [])
            }

            log(
                "MCP",
                f"{tool} fetched ({len(tool_results[tool]['results'])} results)",
                run_id
            )

        except Exception as e:
            log("ERROR", f"{tool} failed: {e}", run_id)
            tool_results[tool] = {"results": []}

    confidence = confidence_scoring_agent(
        tool_results=tool_results,
        company_name=company,
        run_id=run_id
    )

    return {
        "decision": decision,
        "sources": tool_results,
        "confidence": confidence
    }
