
# from typing import Any
# from app.graphs.state import SciqusState
# from app.database.db import save_agent_memory
# from app.llm.llm_client import run_llm
# from app.evaluation.metrics import metrics_store
# from app.analysis.intent_signal_extractor import extract_intent_signals


# # --------------------------------------------------
# # Helper: Compact noisy agent data
# # --------------------------------------------------
# def compact_data(data: Any, limit: int = 5) -> str:
#     if not data:
#         return "No data available"

#     if isinstance(data, dict):
#         if "results" in data and isinstance(data["results"], list):
#             return "\n".join(str(item)[:300] for item in data["results"][:limit])

#         return "\n".join(
#             f"{k}: {str(v)[:300]}" for k, v in list(data.items())[:limit]
#         )

#     if isinstance(data, list):
#         return "\n".join(str(item)[:300] for item in data[:limit])

#     return str(data)[:1000]


# # --------------------------------------------------
# # Helper: Fallback for small / private companies
# # --------------------------------------------------
# def website_fallback(company: str) -> str:
#     return (
#         f"{company} appears to be a privately held organization with a limited "
#         "public digital footprint. Available information suggests involvement in "
#         "technology or consulting-related services. Due to minimal third-party "
#         "coverage, insights are directional and based on limited public signals."
#     )


# # --------------------------------------------------
# # Analysis Agent
# # --------------------------------------------------
# def analysis_agent(state: SciqusState, run_id: str | None = None):
#     """
#     Business Analysis Agent
#     - Uses ALL tool evidence
#     - Injects intent signals explicitly
#     - Never hallucinates
#     """

#     if run_id:
#         metrics_store.start_agent(run_id, "analysis_agent")

#     try:
#         # --------------------------------------------------
#         # 1️⃣ Detect data quality
#         # --------------------------------------------------
#         error_sources = []
#         for key in [
#             "google_results",
#             "jobs_results",
#             "news_results",
#             "glassdoor_results",
#             "adzuna_results",
#             "expansion_signal_results",
#             "builtwith_results",
#             "hn_forum_results",
#         ]:
#             if isinstance(state.get(key), dict) and state[key].get("error"):
#                 error_sources.append(key)

#         data_quality = "low" if error_sources else "normal"

#         # --------------------------------------------------
#         # 2️⃣ Build INTENT SIGNAL BLOCK (🔥 FIX)
#         # --------------------------------------------------
#         intent_signals = state.get("intent_signals", [])

#         if intent_signals:
#             intent_block = "\n".join(
#                 f"- {s['label']} → {s['confidence']} (hits: {s['evidence_hits']})"
#                 for s in intent_signals
#             )
#         else:
#             intent_block = "No strong intent signals detected from available evidence."

#         # --------------------------------------------------
#         # 3️⃣ Build structured prompt
#         # --------------------------------------------------
#         prompt = f"""
# You are a professional business intelligence analyst.

# The company being analyzed is EXACTLY:
# "{state.get("company")}"

# Do NOT invent or replace the company name.

# ----------------------------------------
# KEY INTENT SIGNALS (Rule-based, precomputed):
# {intent_block}

# ----------------------------------------
# Company Context:
# {website_fallback(state.get("company")) if data_quality == "low" else "Sufficient public data available."}

# ----------------------------------------
# Google Evidence:
# {compact_data(state.get("google_results"))}

# ----------------------------------------
# Hiring Evidence (Direct Jobs):
# {compact_data(state.get("jobs_results"))}

# ----------------------------------------
# Hiring Velocity / Growth Signals (Adzuna):
# {compact_data(state.get("adzuna_results"))}

# ----------------------------------------
# Expansion Signals (Website / Careers):
# {compact_data(state.get("expansion_signal_results"))}

# ----------------------------------------
# News / Announcements:
# {compact_data(state.get("news_results"))}

# ----------------------------------------
# Employee Reviews:
# {compact_data(state.get("glassdoor_results"))}

# ----------------------------------------
# Developer / Forum Sentiment:
# {compact_data(state.get("hn_forum_results"))}

# ----------------------------------------
# Technology Stack (BuiltWith):
# {compact_data(state.get("builtwith_results"))}

# ----------------------------------------

# TASK:
# 1. Write a factual business overview (4–5 sentences)
# 2. Identify hiring trend: Growing / Stable / Declining
# 3. Identify expansion status: Expanding / Stable / Unclear
# 4. Classify public sentiment
# 5. Comment briefly on technology maturity
# 6. Provide a short justification

# RULES:
# - Use ONLY the evidence above
# - If evidence is weak, explicitly say so

# FORMAT (FOLLOW EXACTLY):

# Business Overview:
# ...

# Hiring Trend:
# ...

# Expansion Status:
# ...

# Public Sentiment:
# ...

# Technology Maturity:
# ...

# Justification:
# ...
# """

#         # --------------------------------------------------
#         # 4️⃣ Call LLM
#         # --------------------------------------------------
#         try:
#             summary = run_llm(prompt)
#         except Exception:
#             summary = (
#                 f"{state.get('company')} has limited publicly available information. "
#                 "Only a high-level directional assessment is possible."
#             )

#         if not summary or len(summary.strip()) < 120:
#             summary = (
#                 f"{state.get('company')} has limited publicly available information. "
#                 "Available signals suggest basic market presence with no strong indicators."
#             )

#         # --------------------------------------------------
#         # 5️⃣ Prepend intent signals to final answer (🔥 UI FIX)
#         # --------------------------------------------------
#         intent_section = "### 🔎 Key Intent Signals\n"
#         if intent_signals:
#             for s in intent_signals:
#                 intent_section += f"- **{s['label']}** → {s['confidence']}\n"
#         else:
#             intent_section += "- No strong intent signals detected\n"

#         final_summary = intent_section + "\n\n" + summary

#         # --------------------------------------------------
#         # 6️⃣ Save memory
#         # --------------------------------------------------
#         save_agent_memory(
#             agent_name="analysis",
#             category="final_analysis",
#             query=state.get("company"),
#             content=final_summary,
#             confidence=0.75 if data_quality == "low" else 0.9,
#             verified=1,
#         )

#         # --------------------------------------------------
#         # 7️⃣ Update state
#         # --------------------------------------------------
#         state["final_summary"] = final_summary
#         state["confidence_score"] = 75 if data_quality == "low" else 90
#         state["confidence_justification"] = (
#             "Confidence is based on public data volume, consistency, "
#             "and cross-source validation."
#         )

#         if run_id:
#             metrics_store.end_agent(run_id, "analysis_agent", status="success")

#         return state

#     except Exception as e:
#         if run_id:
#             metrics_store.end_agent(run_id, "analysis_agent", status="failed")
#         raise e
from typing import Any
from app.graphs.state import SciqusState
from app.evaluation.metrics import metrics_store
from app.analysis.intent_signal_extractor import extract_intent_signals
from app.llm.llm_client import run_llm   # your working LLM wrapper
from app.utils.logger import log


# --------------------------------------------------
# Helper: Compact noisy agent data
# --------------------------------------------------
def compact_data(data: Any, limit: int = 5) -> str:
    if not data:
        return "No data available"

    if isinstance(data, dict):
        if "results" in data and isinstance(data["results"], list):
            return "\n".join(str(item)[:300] for item in data["results"][:limit])
        return "\n".join(f"{k}: {str(v)[:300]}" for k, v in list(data.items())[:limit])

    if isinstance(data, list):
        return "\n".join(str(item)[:300] for item in data[:limit])

    return str(data)[:1000]


# --------------------------------------------------
# Fallback for small / private companies
# --------------------------------------------------
def website_fallback(company: str) -> str:
    return (
        f"{company} appears to have limited public digital footprint. "
        "Available insights are based on limited public signals."
    )


# --------------------------------------------------
# MAIN ANALYSIS AGENT
# --------------------------------------------------
def analysis_agent(state: SciqusState, run_id: str | None = None):
    """
    Business Intelligence Analysis Agent
    Uses ALL external signals
    Produces structured report like Sciqus AMS PDF
    """

    if run_id:
        metrics_store.start_agent(run_id, "analysis_agent")

    try:
        company = state.get("company", "Unknown Company")

        log("ANALYSIS", f"Generating analysis for {company}", run_id)

        # --------------------------------------------------
        # Detect data quality
        # --------------------------------------------------
        has_data = any(
            state.get(k)
            for k in [
                "google_results",
                "jobs_results",
                "news_results",
                "glassdoor_results",
                "adzuna_results",
                "expansion_signal_results",
                "builtwith_results",
                "hn_forum_results",
            ]
        )

        # --------------------------------------------------
        # Intent signals
        # --------------------------------------------------
        intent_signals = state.get("intent_signals") or extract_intent_signals(
            {k: state.get(k) for k in state.keys()}
        )

        if intent_signals:
            intent_block = "\n".join(
                f"- {s['label']} → {s['confidence']}"
                for s in intent_signals
            )
        else:
            intent_block = "No strong intent signals detected."

        # --------------------------------------------------
        # Prompt
        # --------------------------------------------------
        prompt = f"""
You are a senior business intelligence analyst.

Company:
{company}

--------------------------------
Intent Signals:
{intent_block}

--------------------------------
Google:
{compact_data(state.get("google_results"))}

Jobs:
{compact_data(state.get("jobs_results"))}

Adzuna Expansion:
{compact_data(state.get("adzuna_results"))}

Website Expansion Signals:
{compact_data(state.get("expansion_signal_results"))}

News:
{compact_data(state.get("news_results"))}

Glassdoor Reviews:
{compact_data(state.get("glassdoor_results"))}

Developer Forum Sentiment:
{compact_data(state.get("hn_forum_results"))}

Technology Stack:
{compact_data(state.get("builtwith_results"))}

--------------------------------

TASK:

Write a structured report:

1️⃣ Company Overview  
2️⃣ Hiring Trend  
3️⃣ Expansion Signals  
4️⃣ Public Sentiment  
5️⃣ Technology Maturity  
6️⃣ Final Conclusion  

RULES:
- Use only given evidence
- If weak evidence → say clearly
- Be concise and factual
"""

        # --------------------------------------------------
        # Call LLM
        # --------------------------------------------------
        try:
            summary = run_llm(prompt)
        except Exception as e:
            log("WARN", f"LLM failed: {e}", run_id)
            summary = f"{company} has limited public data."

        if not summary or len(summary.strip()) < 80:
            summary = f"{company} has limited public data."

        # --------------------------------------------------
        # Add intent signals at top
        # --------------------------------------------------
        intent_section = "### 🔎 Key Intent Signals\n"
        if intent_signals:
            for s in intent_signals:
                intent_section += f"- {s['label']} → {s['confidence']}\n"
        else:
            intent_section += "- No strong signals detected\n"

        final_summary = intent_section + "\n\n" + summary

        # --------------------------------------------------
        # Update state
        # --------------------------------------------------
        state["final_summary"] = final_summary

        if run_id:
            metrics_store.end_agent(run_id, "analysis_agent", "success")

        return state

    except Exception as e:
        if run_id:
            metrics_store.end_agent(run_id, "analysis_agent", "failed")
        raise e


# ✅ IMPORTANT — Export correct name
analysis_agent = analysis_agent