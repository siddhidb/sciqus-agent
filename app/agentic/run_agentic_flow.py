
# from app.agents.unified_agent import unified_agent
# from app.mcp_client.mcp_client import call_mcp_tool
# from app.utils.logger import log
# from app.evaluation.metrics import metrics_store

# from app.agents.confidence_agent import confidence_scoring_agent
# from app.agents.analysis_agent import analysis_agent
# from app.analysis.intent_signal_extractor import extract_intent_signals
# from app.graphs.state import SciqusState

# from app.tools.adzuna_jobs_tool import adzuna_jobs_tool
# from app.tools.company_scraper_tool import company_scraper_tool
# from app.tools.builtwith_tool import builtwith_tool
# from app.tools.hn_forum_tool import hn_forum_tool
# import os
# from dotenv import load_dotenv
# load_dotenv()

# def clean_company(text: str):
#     words = text.split()
#     if len(words) > 1:
#         for w in words:
#             if w.istitle():
#                 return w
#     return text

# def resolve_company_url(company: str) -> str:
#     return f"https://{company.lower().replace(' ', '')}.com"


# def run_agentic_flow(query, serpapi_key, gemini_api_key, run_id):
#     serpapi_key = serpapi_key or os.getenv("SERPAPI_KEY")
#     gemini_api_key = gemini_api_key or os.getenv("GOOGLE_API_KEY")
#     metrics_store.start_run(run_id)
#     log("SYSTEM", "Agent flow started", run_id)

#     # 1️⃣ ROUTING
#     decision = unified_agent(query, gemini_api_key, run_id)
#     company = clean_company(decision.get("company", query))
#     log("AGENT", f"Company identified: {company}", run_id)

#     tool_results: dict[str, dict] = {}

#     # 2️⃣ TOOL EXECUTION (ALWAYS DICT SHAPE)
#     for tool in decision.get("tools", []):
#         try:
#             log("MCP", f"Fetching {tool}", run_id)

#             if tool == "expansion_signal":
#                 raw = company_scraper_tool(resolve_company_url(company))
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             elif tool == "adzuna_expansion":
#                 raw = adzuna_jobs_tool(company)
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             elif tool == "builtwith":
#                 raw = builtwith_tool(resolve_company_url(company), run_id)
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             elif tool == "hn_forum":
#                 raw = hn_forum_tool(company)
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             else:
#                 raw = call_mcp_tool(tool, company, serpapi_key)
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             log(
#                 "MCP",
#                 f"{tool} fetched ({len(tool_results[tool]['results'])} results)",
#                 run_id
#             )

#         except Exception as e:
#             log("ERROR", f"{tool} failed: {e}", run_id)
#             tool_results[tool] = {"results": []}

#     # 3️⃣ CONFIDENCE
#     confidence = confidence_scoring_agent(
#         tool_results=tool_results,
#         company_name=company,
#         run_id=run_id
#     )

#     # 4️⃣ INTENT SIGNALS
#     intent_signals = extract_intent_signals(tool_results)

#     # 5️⃣ BUILD STATE
#     state = SciqusState()
#     state["company"] = company
#     state["decision"] = decision
#     state["intent_signals"] = intent_signals

#     state["google_results"] = tool_results.get("google")
#     state["jobs_results"] = tool_results.get("jobs")
#     state["news_results"] = tool_results.get("news")
#     state["glassdoor_results"] = tool_results.get("glassdoor")
#     state["adzuna_results"] = tool_results.get("adzuna_expansion")
#     state["expansion_signal_results"] = tool_results.get("expansion_signal")
#     state["builtwith_results"] = tool_results.get("builtwith")
#     state["hn_forum_results"] = tool_results.get("hn_forum")

#     # 6️⃣ ANALYSIS
#     state = analysis_agent(state, run_id)

#     # ✅ RETURN CONTRACT (DO NOT CHANGE)
#     return {
#         "decision": decision,
#         "answer": state.get("final_summary"),
#         "sources": tool_results,   # MUST stay dict
#         "intent_signals": intent_signals,
#         "confidence": confidence
#     }
# from app.agents.unified_agent import unified_agent
# from app.mcp_client.mcp_client import call_mcp_tool
# from app.utils.logger import log
# from app.evaluation.metrics import metrics_store

# from app.agents.confidence_agent import confidence_scoring_agent
# from app.agents.analysis_agent import analysis_agent
# from app.analysis.intent_signal_extractor import extract_intent_signals
# from app.graphs.state import SciqusState

# from app.tools.adzuna_jobs_tool import adzuna_jobs_tool
# from app.tools.company_scraper_tool import company_scraper_tool
# from app.tools.builtwith_tool import builtwith_tool
# from app.tools.hn_forum_tool import hn_forum_tool
# import os
# from dotenv import load_dotenv
# load_dotenv()

# def clean_company(text: str):
#     words = text.split()
#     if len(words) > 1:
#         for w in words:
#             if w.istitle():
#                 return w
#     return text

# def resolve_company_url(company: str) -> str:
#     return f"https://{company.lower().replace(' ', '')}.com"


# def run_agentic_flow(query, serpapi_key, gemini_api_key, run_id):
#     serpapi_key = serpapi_key or os.getenv("SERPAPI_KEY")
#     gemini_api_key = gemini_api_key or os.getenv("GOOGLE_API_KEY")
#     metrics_store.start_run(run_id)
#     log("SYSTEM", "Agent flow started", run_id)

#     # 1️⃣ ROUTING
#     decision = unified_agent(query, gemini_api_key, run_id)
#     company = clean_company(decision.get("company", query))
#     log("AGENT", f"Company identified: {company}", run_id)

#     tool_results: dict[str, dict] = {}

#     # 2️⃣ TOOL EXECUTION (ALWAYS DICT SHAPE)
#     for tool in decision.get("tools", []):
#         try:
#             log("MCP", f"Fetching {tool}", run_id)

#             if tool == "expansion_signal":
#                 raw = company_scraper_tool(resolve_company_url(company))
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             elif tool == "adzuna_expansion":
#                 raw = adzuna_jobs_tool(company)
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             elif tool == "builtwith":
#                 raw = builtwith_tool(resolve_company_url(company), run_id)
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             elif tool == "hn_forum":
#                 raw = hn_forum_tool(company)
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             else:
#                 raw = call_mcp_tool(tool, company, serpapi_key)
#                 tool_results[tool] = {"results": raw.get("results", [])}

#             log(
#                 "MCP",
#                 f"{tool} fetched ({len(tool_results[tool]['results'])} results)",
#                 run_id
#             )

#         except Exception as e:
#             log("ERROR", f"{tool} failed: {e}", run_id)
#             tool_results[tool] = {"results": []}

#     # 3️⃣ CONFIDENCE
#     confidence = confidence_scoring_agent(
#         tool_results=tool_results,
#         company_name=company,
#         run_id=run_id
#     )

#     # 4️⃣ INTENT SIGNALS
#     intent_signals = extract_intent_signals(tool_results)

#     # 5️⃣ BUILD STATE
#     state = SciqusState()
#     state["company"] = company
#     state["decision"] = decision
#     state["intent_signals"] = intent_signals

#     state["google_results"] = tool_results.get("google")
#     state["jobs_results"] = tool_results.get("jobs")
#     state["news_results"] = tool_results.get("news")
#     state["glassdoor_results"] = tool_results.get("glassdoor")
#     state["adzuna_results"] = tool_results.get("adzuna_expansion")
#     state["expansion_signal_results"] = tool_results.get("expansion_signal")
#     state["builtwith_results"] = tool_results.get("builtwith")
#     state["hn_forum_results"] = tool_results.get("hn_forum")

#     # 6️⃣ ANALYSIS
#     state = analysis_agent(state, run_id)

#     # ✅ RETURN CONTRACT (DO NOT CHANGE)
#     return {
#         "decision": decision,
#         "answer": state.get("final_summary"),
#         "sources": tool_results,   # MUST stay dict
#         "intent_signals": intent_signals,
#         "confidence": confidence
#     }
# # import os
# # from dotenv import load_dotenv
# # load_dotenv()

# # from app.agents.unified_agent import unified_agent
# # from app.utils.logger import log
# # from app.evaluation.metrics import metrics_store

# # from app.tools.jobs_tool import fetch_jobs
# # from app.tools.news_tool import fetch_news
# # from app.tools.serpapi_tool import serpapi_search
# # from app.tools.adzuna_jobs_tool import adzuna_jobs_tool
# # from app.tools.company_scraper_tool import company_scraper_tool


# # def run_agentic_flow(query, serpapi_key=None, gemini_api_key=None, run_id="run"):

# #     serpapi_key = serpapi_key or os.getenv("SERPAPI_KEY")

# #     metrics_store.start_run(run_id)
# #     log("SYSTEM", "Agent flow started", run_id)

# #     # --------------------------------------------------
# #     # 1️⃣ ROUTING
# #     # --------------------------------------------------
# #     decision = unified_agent(query, gemini_api_key, run_id)
# #     company = decision.get("company", query)

# #     # 🔥 FIX-3 HERE
# #     if not decision.get("tools"):
# #         log("WARN", "No tools from unified agent → using defaults", run_id)
# #         decision["tools"] = [
# #             "google",
# #             "news",
# #             "jobs",
# #             "adzuna_expansion",
# #             "expansion_signal"
# #         ]

# #     log("AGENT", f"Company identified: {company}", run_id)
# #     log("AGENT", f"Tools selected: {decision['tools']}", run_id)

# #     tool_results = {}

# #     # --------------------------------------------------
# #     # 2️⃣ TOOL EXECUTION
# #     # --------------------------------------------------
# #     for tool in decision["tools"]:
# #         try:
# #             log("MCP", f"Fetching {tool}", run_id)

# #             if tool == "google":
# #                 results = serpapi_search(company, serpapi_key)

# #             elif tool == "news":
# #                 results = fetch_news(company, serpapi_key)["results"]

# #             elif tool == "jobs":
# #                 results = fetch_jobs(company, serpapi_key)["results"]

# #             elif tool == "adzuna_expansion":
# #                 results = adzuna_jobs_tool(company)["results"]

# #             elif tool == "expansion_signal":
# #                 results = company_scraper_tool(
# #                     f"https://{company.lower().replace(' ', '')}.com"
# #                 )["results"]

# #             else:
# #                 results = []

# #             tool_results[tool] = {"results": results}
# #             log("MCP", f"{tool} fetched ({len(results)} results)", run_id)

# #         except Exception as e:
# #             log("ERROR", f"{tool} failed: {e}", run_id)
# #             tool_results[tool] = {"results": []}

# #     return {
# #         "decision": decision,
# #         "sources": tool_results
# #     }
# # import os
# # from dotenv import load_dotenv
# # load_dotenv()

# # from app.agents.unified_agent import unified_agent
# # from app.utils.logger import log
# # from app.evaluation.metrics import metrics_store

# # from app.tools.jobs_tool import fetch_jobs
# # from app.tools.news_tool import fetch_news
# # from app.tools.serpapi_tool import serpapi_search
# # from app.tools.adzuna_jobs_tool import adzuna_jobs_tool
# # from app.tools.company_scraper_tool import company_scraper_tool


# # def run_agentic_flow(query, serpapi_key=None, gemini_api_key=None, run_id="run"):

# #     serpapi_key = serpapi_key or os.getenv("SERPAPI_KEY")

# #     metrics_store.start_run(run_id)
# #     log("SYSTEM", "Agent flow started", run_id)

# #     # --------------------------------------------------
# #     # 1️⃣ ROUTING
# #     # --------------------------------------------------
# #     decision = unified_agent(query, gemini_api_key, run_id)
# #     company = decision.get("company", query)

# #     # 🔥 FIX-3 HERE
# #     if not decision.get("tools"):
# #         log("WARN", "No tools from unified agent → using defaults", run_id)
# #         decision["tools"] = [
# #             "google",
# #             "news",
# #             "jobs",
# #             "adzuna_expansion",
# #             "expansion_signal"
# #         ]

# #     log("AGENT", f"Company identified: {company}", run_id)
# #     log("AGENT", f"Tools selected: {decision['tools']}", run_id)

# #     tool_results = {}

# #     # --------------------------------------------------
# #     # 2️⃣ TOOL EXECUTION
# #     # --------------------------------------------------
# #     for tool in decision["tools"]:
# #         try:
# #             log("MCP", f"Fetching {tool}", run_id)

# #             if tool == "google":
# #                 results = serpapi_search(company, serpapi_key)

# #             elif tool == "news":
# #                 results = fetch_news(company, serpapi_key)["results"]

# #             elif tool == "jobs":
# #                 results = fetch_jobs(company, serpapi_key)["results"]

# #             elif tool == "adzuna_expansion":
# #                 results = adzuna_jobs_tool(company)["results"]

# #             elif tool == "expansion_signal":
# #                 results = company_scraper_tool(
# #                     f"https://{company.lower().replace(' ', '')}.com"
# #                 )["results"]

# #             else:
# #                 results = []

# #             tool_results[tool] = {"results": results}
# #             log("MCP", f"{tool} fetched ({len(results)} results)", run_id)

# #         except Exception as e:
# #             log("ERROR", f"{tool} failed: {e}", run_id)
# #             tool_results[tool] = {"results": []}

# #     return {
# #         "decision": decision,
# #         "sources": tool_results
# #     }

import os
from dotenv import load_dotenv
load_dotenv(override=True)

from app.agents.unified_agent import unified_agent
from app.mcp_client.mcp_client import call_mcp_tool
from app.utils.logger import log
from app.evaluation.metrics import metrics_store

from signals.external_signal_llm import extract_external_signals_llm
from signals.external_signal_processor import preprocess_external_data
from signals.signal_normalizer import normalize_signals


# ---------------------------------------------------------
# MAIN FLOW
# ---------------------------------------------------------
def run_agentic_flow(query, serpapi_key=None, gemini_api_key=None, run_id="run"):

    serpapi_key = serpapi_key or os.getenv("SERPAPI_KEY")

    metrics_store.start_run(run_id)
    log("SYSTEM", "Agent flow started", run_id)

    # -------------------------------------------------
    # 1️⃣ ROUTING
    # -------------------------------------------------
    decision = unified_agent(query, gemini_api_key, run_id)
    company = decision.get("company", query)

    # 🔥 FIX → ALWAYS HAVE TOOLS
    if not decision.get("tools"):
        log("WARN", "No tools → using defaults", run_id)
        decision["tools"] = ["google", "news", "jobs", "adzuna_expansion", "expansion_signal"]

    log("AGENT", f"Company identified: {company}", run_id)
    log("AGENT", f"Tools selected: {decision['tools']}", run_id)

    tool_results = {}

    # -------------------------------------------------
    # 2️⃣ TOOL EXECUTION
    # -------------------------------------------------
    for tool in decision["tools"]:
        try:
            log("MCP", f"Fetching {tool}", run_id)
            raw = call_mcp_tool(tool, company, serpapi_key)
            results = raw.get("results", []) if isinstance(raw, dict) else []
            tool_results[tool] = {"results": results}
            log("MCP", f"{tool} fetched ({len(results)} results)", run_id)

        except Exception as e:
            log("ERROR", f"{tool} failed: {e}", run_id)
            tool_results[tool] = {"results": []}

    print("\n🔎 RAW TOOL RESULTS:")
    print(tool_results)

    # -------------------------------------------------
    # 3️⃣ EXTERNAL SIGNAL EXTRACTION
    # -------------------------------------------------
    evidence = preprocess_external_data(tool_results)

    print("\n📊 EXTRACTED EVIDENCE:")
    print(evidence)

    external_signals = extract_external_signals_llm(company, tool_results)

    print("\n🧠 RAW EXTERNAL SIGNALS:")
    print(external_signals)

    normalized = normalize_signals(external_signals)

    print("\n📈 NORMALIZED SIGNALS:")
    print(normalized)

    # -------------------------------------------------
    # RETURN
    # -------------------------------------------------
    return {
        "decision": decision,
        "sources": tool_results,
        "external_signals": external_signals,
        "normalized_signals": normalized,
        "evidence": evidence
    }