# # # from app.llm.llm_client import run_llm_json

# # # DEFAULT_EXTERNAL_SIGNALS = {
# # #     "hiring_growth": "UNKNOWN",
# # #     "expansion_signal": "UNKNOWN",
# # #     "news_sentiment": "UNKNOWN",
# # #     "tech_maturity": "UNKNOWN",
# # #     "developer_sentiment": "UNKNOWN",
# # #     "funding_signal": "UNKNOWN",
# # #     "market_momentum": "UNKNOWN"
# # # }

# # # def extract_external_signals_llm(company: str, tool_results: dict):

# # #     if not tool_results:
# # #         return DEFAULT_EXTERNAL_SIGNALS

# # #     prompt = f"""
# # # You are a senior market intelligence analyst.

# # # Company: {company}

# # # Analyze raw external data and extract business signals.

# # # Return ONLY JSON.

# # # Signals:
# # # - hiring_growth → HIGH | MEDIUM | LOW | UNKNOWN
# # # - expansion_signal → STRONG | MODERATE | NONE | UNKNOWN
# # # - news_sentiment → POSITIVE | NEGATIVE | NEUTRAL | UNKNOWN
# # # - tech_maturity → MODERN | MIXED | LEGACY | UNKNOWN
# # # - developer_sentiment → POSITIVE | NEGATIVE | NEUTRAL | UNKNOWN
# # # - funding_signal → STRONG | WEAK | NONE | UNKNOWN
# # # - market_momentum → HIGH | MEDIUM | LOW | UNKNOWN

# # # Raw Data:
# # # {tool_results}
# # # """

# # #     try:
# # #         signals = run_llm_json(prompt, task="signals")
# # #         if isinstance(signals, dict):
# # #             for k in DEFAULT_EXTERNAL_SIGNALS:
# # #                 signals.setdefault(k, "UNKNOWN")
# # #             return signals
# # #     except:
# # #         pass

# # #     return DEFAULT_EXTERNAL_SIGNALS

# # from app.llm.llm_client import run_llm_json
# # from .external_signal_processor import preprocess_external_data


# # def extract_external_signals_llm(company: str, tool_results: dict):
# #     """
# #     Convert raw tool outputs → structured external signals
# #     WITH SCORE + REASON
# #     """
# #     evidence = preprocess_external_data(tool_results)

# #     prompt = f"""
# # You are a senior market intelligence analyst.

# # Company: {company}

# # You are given raw external data from multiple sources.

# # Analyze carefully and extract business signals.
# # Evidence:
# # {evidence}

# # Rules:
# # Use ONLY evidence numbers.
# # Do NOT invent numbers.
# # Return ONLY JSON in this EXACT format:

# # {{
# #   "hiring_growth": {{
# #       "label": "HIGH | MEDIUM | LOW",
# #       "score": 0-1,
# #       "reason": "why"
# #   }},
# #   "expansion_signal": {{
# #       "label": "STRONG | MODERATE | NONE",
# #       "score": 0-1,
# #       "reason": "why"
# #   }},
# #   "news_sentiment": {{
# #       "label": "POSITIVE | NEGATIVE | NEUTRAL",
# #       "score": 0-1,
# #       "reason": "why"
# #   }},
# #   "tech_maturity": {{
# #       "label": "MODERN | MIXED | LEGACY | UNKNOWN",
# #       "score": 0-1,
# #       "reason": "why"
# #   }},
# #   "developer_sentiment": {{
# #       "label": "POSITIVE | NEGATIVE | NEUTRAL | UNKNOWN",
# #       "score": 0-1,
# #       "reason": "why"
# #   }},
# #   "funding_signal": {{
# #       "label": "STRONG | WEAK | NONE",
# #       "score": 0-1,
# #       "reason": "why"
# #   }},
# #   "market_momentum": {{
# #       "label": "HIGH | MEDIUM | LOW",
# #       "score": 0-1,
# #       "reason": "why"
# #   }}
# # }}

# # Rules:
# # • Use evidence count from data
# # • If no evidence → score 0.2
# # • Never hallucinate

# # Raw Data:
# # {tool_results}
# # """

# #     return run_llm_json(prompt, task="signals")

# # signals/external_signal_llm.py

# from app.llm.llm_client import run_llm_json
# from .external_signal_processor import preprocess_external_data


# DEFAULT_EXTERNAL_SIGNALS = {
#     "hiring_growth": {"label": "UNKNOWN", "score": 0.2, "reason": "No data"},
#     "expansion_signal": {"label": "NONE", "score": 0.2, "reason": "No data"},
#     "news_sentiment": {"label": "NEUTRAL", "score": 0.2, "reason": "No data"},
#     "tech_maturity": {"label": "UNKNOWN", "score": 0.2, "reason": "No data"},
#     "developer_sentiment": {"label": "UNKNOWN", "score": 0.2, "reason": "No data"},
#     "funding_signal": {"label": "NONE", "score": 0.2, "reason": "No data"},
#     "market_momentum": {"label": "LOW", "score": 0.2, "reason": "No data"},
# }


# def extract_external_signals_llm(company: str, tool_results: dict):
#     """
#     Convert raw tool outputs → structured external signals
#     Uses only structured evidence → avoids hallucination.
#     """

#     evidence = preprocess_external_data(tool_results)

#     prompt = f"""
# You are a senior market intelligence analyst.

# Company: {company}

# Evidence (ONLY truth source):
# {evidence}

# IMPORTANT RULES:
# • Use ONLY evidence numbers.
# • DO NOT invent job counts or news.
# • If evidence missing → score = 0.2
# • Return ONLY ONE JSON object.
# • NO explanation text.
# • NO markdown.

# JSON FORMAT:

# {{
# "hiring_growth": {{"label": "HIGH|MEDIUM|LOW", "score": 0-1, "reason": ""}},
# "expansion_signal": {{"label": "STRONG|MODERATE|NONE", "score": 0-1, "reason": ""}},
# "news_sentiment": {{"label": "POSITIVE|NEGATIVE|NEUTRAL", "score": 0-1, "reason": ""}},
# "tech_maturity": {{"label": "MODERN|MIXED|LEGACY|UNKNOWN", "score": 0-1, "reason": ""}},
# "developer_sentiment": {{"label": "POSITIVE|NEGATIVE|NEUTRAL|UNKNOWN", "score": 0-1, "reason": ""}},
# "funding_signal": {{"label": "STRONG|WEAK|NONE", "score": 0-1, "reason": ""}},
# "market_momentum": {{"label": "HIGH|MEDIUM|LOW", "score": 0-1, "reason": ""}}
# }}
# """

#     try:
#         result = run_llm_json(prompt, task="signals")

#         if not isinstance(result, dict):
#             return DEFAULT_EXTERNAL_SIGNALS

#         return result

#     except Exception as e:
#         print("⚠ External signal LLM failed:", e)
#         return DEFAULT_EXTERNAL_SIGNALS

import os
import json
from dotenv import load_dotenv
from groq import Groq

from .external_signal_processor import preprocess_external_data

load_dotenv()

# ===============================
# GROQ CLIENT
# ===============================
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ===============================
# DEFAULT SIGNALS
# ===============================
DEFAULT_EXTERNAL_SIGNALS = {
    "hiring_growth": {"label": "UNKNOWN", "score": 0.2, "reason": "No data"},
    "expansion_signal": {"label": "NONE", "score": 0.2, "reason": "No data"},
    "news_sentiment": {"label": "NEUTRAL", "score": 0.2, "reason": "No data"},
    "tech_maturity": {"label": "UNKNOWN", "score": 0.2, "reason": "No data"},
    "developer_sentiment": {"label": "UNKNOWN", "score": 0.2, "reason": "No data"},
    "funding_signal": {"label": "NONE", "score": 0.2, "reason": "No data"},
    "market_momentum": {"label": "LOW", "score": 0.2, "reason": "No data"},
}


# ===============================
# HELPER → SAFE JSON PARSE
# ===============================
def extract_json(text: str):
    """Extract JSON safely from LLM text"""
    try:
        start = text.find("{")
        end = text.rfind("}") + 1
        return json.loads(text[start:end])
    except Exception:
        return None


# ===============================
# MAIN FUNCTION
# ===============================
def extract_external_signals_llm(company: str, tool_results: dict):
    """
    Convert raw tool outputs → structured external signals
    Using GROQ smart model
    """

    evidence = preprocess_external_data(tool_results)

    prompt = f"""
You are a senior market intelligence analyst.

Company: {company}

Evidence:
{evidence}

STRICT RULES:
• Use ONLY numbers from evidence
• DO NOT invent job/news counts
• If no data → label UNKNOWN, score 0.2
• Return ONLY JSON
• No markdown
• No explanation text
• Finds New Technologies → TECH_MATURITY signal
• finds Funding Details → FUNDING_SIGNAL
JSON FORMAT:

{{
"hiring_growth": {{"label": "HIGH|MEDIUM|LOW|UNKNOWN", "score": 0-1, "reason": ""}},
"expansion_signal": {{"label": "STRONG|MODERATE|NONE|UNKNOWN", "score": 0-1, "reason": ""}},
"news_sentiment": {{"label": "POSITIVE|NEGATIVE|NEUTRAL|UNKNOWN", "score": 0-1, "reason": ""}},
"tech_maturity": {{"label": "MODERN|MIXED|LEGACY|UNKNOWN", "score": 0-1, "reason": ""}},
"developer_sentiment": {{"label": "POSITIVE|NEGATIVE|NEUTRAL|UNKNOWN", "score": 0-1, "reason": ""}},
"funding_signal": {{"label": "STRONG|WEAK|NONE|UNKNOWN", "score": 0-1, "reason": ""}},
"market_momentum": {{"label": "HIGH|MEDIUM|LOW|UNKNOWN", "score": 0-1, "reason": ""}}
}}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",   # BEST small smart model
            temperature=0.1,
            messages=[{"role": "user", "content": prompt}],
        )

        text = response.choices[0].message.content.strip()

        result = extract_json(text)

        if not isinstance(result, dict):
            print("⚠ LLM returned invalid JSON")
            return DEFAULT_EXTERNAL_SIGNALS

        # Fill missing keys
        for k in DEFAULT_EXTERNAL_SIGNALS:
            result.setdefault(k, DEFAULT_EXTERNAL_SIGNALS[k])

        return result

    except Exception as e:
        print("⚠ External signal LLM failed:", e)
        return DEFAULT_EXTERNAL_SIGNALS