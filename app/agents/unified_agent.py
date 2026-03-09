
# import json
# import re
# from app.llm.gemini_llm import GeminiLLM
# from app.utils.logger import log
# from app.evaluation.metrics import metrics_store
# import os
# from dotenv import load_dotenv
# load_dotenv()
# def clean_company(text: str):
#     # removes words like Analyze, show, check, etc.
#     words = text.split()
#     if len(words) > 1:
#         for w in words:
#             if w.istitle():
#                 return w
#     return text
# SYSTEM_PROMPT = """
# You are a routing agent.

# Rules:
# - Decide intent and tools ONLY
# - Respond ONLY with valid JSON
# - No explanations
# """

# print("🔥 LOADED unified_agent.py FROM COPY (2)")

# # ============================
# # SAFE JSON EXTRACTION
# # ============================
# def extract_json(text: str):
#     """
#     Handles raw JSON, fenced ```json blocks, and extra text safely
#     """
#     if not text:
#         raise ValueError("Empty LLM response")

#     text = text.strip()

#     # Remove markdown fences if present
#     text = re.sub(
#         r"^```json|```$",
#         "",
#         text,
#         flags=re.IGNORECASE | re.MULTILINE
#     ).strip()

#     start = text.find("{")
#     end = text.rfind("}") + 1

#     if start == -1 or end == -1:
#         raise ValueError("No JSON object found in LLM response")

#     return json.loads(text[start:end])


# # ============================
# # TOOL ENFORCEMENT (CRITICAL)
# # ============================
# def enforce_tools(decision: dict):
#     """
#     Ensures tools are NEVER empty and always match intent
#     """
#     intent = decision.get("intent")
#     tools = decision.get("tools", [])

#     if tools:
#         return decision

#     if intent == "expansion":
#         decision["tools"] = [
#             "adzuna_expansion",
#             "news"
#         ]


#     elif intent == "developer_sentiment":
#         decision["tools"] = ["hn_forum"]

#     elif intent in ["jobs", "hiring"]:
#         decision["tools"] = [
#             "jobs",
#             "adzuna_expansion",
#             "glassdoor"
#         ]

#     elif intent == "news":
#         decision["tools"] = ["news"]

#     elif intent == "overview":
#         decision["tools"] = ["google"]

#     else:
#         decision["tools"] = [
#             "google",
#             "news",
#             "jobs",
#             "expansion_signal"
#         ]

#     decision.setdefault("reasoning", {})
#     decision["reasoning"]["tools_enforced"] = True

#     return decision


# # ============================
# # RULE-BASED FALLBACK
# # ============================
# def rule_based_fallback(query: str):
#     q = query.lower()

#     if any(k in q for k in [
#         "developer", "engineer", "forum", "hacker news",
#         "what are developers saying", "tech community", "hn"
#     ]):
#         return {
#             "company": query,
#             "intent": "developer_sentiment",
#             "tools": ["hn_forum"],
#             "analysis_required": True,
#             "display_mode": "analysis",
#             "reasoning": {"source": "fallback"}
#         }
    
#     # 
#     if any(k in q for k in ["Technology stack ", "tech", "builtwith"]):
#         return {
#             "company": query,
#             "intent": "tech",
#             "tools": ["builwith"],
#             "analysis_required": True,
#             "display_mode": "analysis",
#             "reasoning": {"source": "fallback"}
#         }
#     # 
    
#     if any(k in q for k in ["expand", "expansion", "growth", "scaling", "new office"]):
#         return {
#             "company": query,
#             "intent": "expansion",
#             "tools": ["expansion_signal", "adzuna_expansion", "news"],
#             "analysis_required": True,
#             "display_mode": "analysis",
#             "reasoning": {"source": "fallback"}
#         }

#     if any(k in q for k in ["job", "jobs", "hiring", "careers", "openings"]):
#         return {
#             "company": query,
#             "intent": "jobs",
#             "tools": ["jobs", "adzuna_expansion", "glassdoor"],
#             "analysis_required": True,
#             "display_mode": "analysis",
#             "reasoning": {"source": "fallback"}
#         }

#     if any(k in q for k in ["news", "update", "announcement"]):
#         return {
#             "company": query,
#             "intent": "news",
#             "tools": ["news"],
#             "analysis_required": True,
#             "display_mode": "analysis",
#             "reasoning": {"source": "fallback"}
#         }

#     if any(k in q for k in ["tech", "technology", "stack", "builtwith"]):
#         return {
#             "company": query,
#             "intent": "technology",
#             "tools": ["builtwith"],
#             "analysis_required": False,
#             "display_mode": "analysis",
#             "reasoning": {"source": "fallback"}
#         }

#     return {
#         "company": query,
#         "intent": "overview",
#         "tools": ["google"],
#         "analysis_required": True,
#         "display_mode": "analysis",
#         "reasoning": {"source": "fallback"}
#     }


# # ============================
# # UNIFIED AGENT (FINAL)
# # ============================
# def unified_agent(query: str, gemini_api_key: str, run_id: str):
#     metrics_store.start_agent(run_id, "unified_agent")
#     log("AGENT", "Routing user query", run_id)

#     try:
#         llm = GeminiLLM(api_key=gemini_api_key)

#         prompt = f"""
# User query:
# {query}

# INTENT → TOOL RULES:
# - Expansion → ["expansion_signal", "adzuna_expansion", "news"]
# - Jobs / Hiring → ["jobs", "adzuna_expansion", "glassdoor"]
# - Overview → ["google"]
# - News → ["news"]
# - Broad / unclear → ["google", "news", "jobs", "expansion_signal"]
# - Technology stack / tech / builtwith → ["builtwith"]
# - Developer sentiment / forums / community → ["hn_forum"]
# Return JSON ONLY:
# {{
#   "company": "string",
#   "intent": "| expansion | jobs | hiring | overview | news | developer_sentiment | full_analysis",
#   "tools": [],
#   "analysis_required": true,
#   "display_mode": "analysis",
#   "reasoning": {{}}
# }}
# """

#         raw = llm.generate(SYSTEM_PROMPT + prompt)
#         log("DEBUG", f"RAW => {raw}", run_id)

#         decision = extract_json(raw)
#         decision = enforce_tools(decision)

#         metrics_store.end_agent(run_id, "unified_agent", "success")
#         return decision

#     except Exception as e:
#         # 🔴 Gemini quota / parsing / network failure
#         log("WARN", f"Unified agent fallback triggered: {e}", run_id)
#         metrics_store.end_agent(run_id, "unified_agent", "fallback")

#         return rule_based_fallback(query)
# # import json
# # import re
# # import os
# # from dotenv import load_dotenv

# # from app.llm.gemini_llm import GeminiLLM
# # from app.utils.logger import log
# # from app.evaluation.metrics import metrics_store

# # load_dotenv()
# # print("🔥 LOADED unified_agent.py FIXED")

# # # ======================================
# # # CLEAN COMPANY NAME
# # # ======================================
# # def clean_company(query: str):
# #     words = re.findall(r"[A-Za-z][A-Za-z0-9&.-]*", query)

# #     ignore = {
# #         "Latest","News","Jobs","Hiring","Analyze",
# #         "Show","Check","Alerts","At","And"
# #     }

# #     for w in words:
# #         if w[0].isupper() and w not in ignore:
# #             return w

# #     return words[-1] if words else query


# # # ======================================
# # # SAFE JSON
# # # ======================================
# # def extract_json(text: str):

# #     text = re.sub(r"```json|```", "", text, flags=re.I).strip()

# #     start = text.find("{")
# #     end = text.rfind("}") + 1
# #     if start == -1:
# #         raise ValueError("No JSON found")

# #     data = json.loads(text[start:end])

# #     # FIX intent list bug
# #     if isinstance(data.get("intent"), list):
# #         data["intent"] = data["intent"][0]

# #     return data


# # # ======================================
# # # TOOL ENFORCER
# # # ======================================
# # def enforce_tools(decision):

# #     intent = decision.get("intent")

# #     mapping = {
# #         "jobs": ["jobs", "adzuna_expansion"],
# #         "news": ["news"],
# #         "expansion": ["expansion_signal", "adzuna_expansion"],
# #         "overview": ["google"],
# #         "full_analysis": ["google", "news", "jobs", "expansion_signal"]
# #     }

# #     decision["tools"] = mapping.get(
# #         intent,
# #         ["google", "news", "jobs"]
# #     )

# #     return decision


# # # ======================================
# # # FALLBACK
# # # ======================================
# # def fallback(query):

# #     q = query.lower()

# #     if "job" in q or "hiring" in q:
# #         intent = "jobs"
# #     elif "news" in q:
# #         intent = "news"
# #     else:
# #         intent = "overview"

# #     return {
# #         "company": clean_company(query),
# #         "intent": intent,
# #         "tools": [],
# #         "analysis_required": True,
# #         "display_mode": "analysis",
# #     }


# # # ======================================
# # # MAIN AGENT
# # # ======================================
# # def unified_agent(query, gemini_api_key=None, run_id="run"):

# #     metrics_store.start_agent(run_id, "unified_agent")

# #     gemini_api_key = gemini_api_key or os.getenv("GEMINI_API_KEY")

# #     try:
# #         llm = GeminiLLM(api_key=gemini_api_key)

# #         prompt = f"""
# # User query: {query}

# # Return ONLY JSON:
# # {{
# #  "company": "company name",
# #  "intent": "jobs | news | expansion | overview | full_analysis",
# #  "tools": []
# # }}
# # """

# #         raw = llm.generate(prompt)
# #         log("DEBUG", f"RAW => {raw}", run_id)

# #         decision = extract_json(raw)
# #         decision["company"] = clean_company(decision["company"])
# #         decision = enforce_tools(decision)

# #         return decision

# #     except Exception as e:
# #         log("WARN", f"Unified fallback: {e}", run_id)
# #         return fallback(query)



import json
from app.llm.gemini_llm import GeminiLLM
from app.utils.logger import log
from app.evaluation.metrics import metrics_store


SYSTEM_PROMPT = """
You are a Unified Agent for company intelligence.

Rules:
- Respond ONLY with valid JSON
- No markdown
- No explanations
- JSON must start with { and end with }
"""


def extract_json(text: str):
    text = text.strip()
    start = text.find("{")
    end = text.rfind("}") + 1
    return json.loads(text[start:end])


def unified_agent(query: str, gemini_api_key: str, run_id: str):

    metrics_store.start_agent(run_id, "unified_agent")
    log("AGENT", "Starting intent & company analysis", run_id)

    try:
        llm = GeminiLLM(api_key=gemini_api_key)

        prompt = f"""
User query:
{query}

Return JSON ONLY in this structure:

{{
  "company": "string",
  "intent": "news | jobs | reviews | overview | full_analysis",
  "tools": ["google", "news", "jobs", "glassdoor"],
  "analysis_required": true,
  "display_mode": "analysis",
  "reasoning": {{}}
}}
"""

        raw = llm.generate(SYSTEM_PROMPT + prompt)
        log("DEBUG", f"RAW GEMINI OUTPUT => {raw}", run_id)

        decision = extract_json(raw)

        metrics_store.end_agent(run_id, "unified_agent", "success")
        return decision

    except Exception as e:
        metrics_store.end_agent(run_id, "unified_agent", "failed")
        log("ERROR", f"Unified agent failed: {e}", run_id)

        return {
            "company": query,
            "intent": "full_analysis",
            "tools": ["google", "news", "jobs", "glassdoor"],
            "analysis_required": True,
            "display_mode": "analysis",
            "reasoning": {}
        }
