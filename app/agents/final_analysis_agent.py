
from app.agents.sentiment_engine import classify_sentiment
from app.analysis.intent_signal_extractor import extract_intent_signals
from app.llm.gemini_llm import GeminiLLM
from app.utils.logger import log


def analyze_results(decision, tool_results, gemini_api_key, run_id):
    if not decision.get("analysis_required", True):
        return None

    if not isinstance(tool_results, dict):
        log("WARN", f"Expected dict tool_results, got {type(tool_results)}", run_id)
        return "Analysis unavailable due to malformed tool data."

    company = decision.get("company", "").strip()

    log("ANALYSIS", "Generating analysis with sentiment + intent signals", run_id)

    # 1️⃣ Evidence extraction
    evidence = []
    for payload in tool_results.values():
        for item in payload.get("results", [])[:5]:
            for k in ("title", "snippet", "review", "pros", "cons"):
                if isinstance(item.get(k), str):
                    evidence.append(item[k])

    sentiment = classify_sentiment(evidence)
    intent_signals = extract_intent_signals(tool_results)

    intent_block = (
        "\n".join(f"- {s['label']} → {s['confidence']}" for s in intent_signals)
        if intent_signals else
        "No strong intent signals detected."
    )

    llm = GeminiLLM(api_key=gemini_api_key)

    prompt = f"""
You are a professional business intelligence analyst.

The company being analyzed is EXACTLY:
"{company}"

You MUST use this exact name everywhere.
Do NOT invent or replace the company.

----------------------------------------
Key Intent Signals:
{intent_block}

----------------------------------------
Public Sentiment:
- Sentiment: {sentiment['sentiment']}
- Signals: {sentiment['signals']}

----------------------------------------

Generate:

### 1. Company Overview
### 2. Recent Activity & Visibility
### 3. Hiring & Expansion Signals
### 4. Public Sentiment
### 5. Intent-Based Conclusion
"""

    try:
        return llm.generate(prompt, max_tokens=1500)
    except Exception as e:
        log("WARN", f"LLM error: {e}", run_id)
        return "Analysis unavailable due to LLM error."
