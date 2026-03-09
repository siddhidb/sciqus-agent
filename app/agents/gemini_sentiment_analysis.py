from app.llm.gemini_llm import GeminiLLM
from app.utils.logger import log
from google.genai.errors import ClientError, ServerError


def gemini_sentiment_agent(
    company: str,
    tool_results: dict,
    gemini_api_key: str,
    run_id: str
):
    """
    Gemini-based sentiment classifier.
    No hardcoded rules. Evidence-driven only.
    """

    log("SENTIMENT", "Running Gemini sentiment refinement", run_id)

    # 🔹 Compact payload (titles + snippets only)
    evidence = {}

    for tool, payload in tool_results.items():
        evidence[tool] = [
            {
                "title": item.get("title"),
                "snippet": item.get("snippet"),
                "review": item.get("review"),
            }
            for item in payload.get("results", [])[:8]
        ]

    llm = GeminiLLM(api_key=gemini_api_key)

    prompt = f"""
You are a business intelligence analyst.

Company: {company}

You are given evidence from multiple sources:
- Google search results
- News articles
- Job listings
- Employee reviews (Glassdoor)

EVIDENCE:
{evidence}

TASK:
1. Classify overall public sentiment as ONE of:
   - Positive
   - Neutral
   - Mixed
   - Negative

2. Provide a short justification (2–3 sentences).
3. Mention which sources influenced the decision.

RULES:
- Use ONLY the provided evidence.
- Do NOT invent facts.
- If evidence is weak, still choose the closest sentiment and explain uncertainty.

FORMAT (STRICT JSON ONLY):

{{
  "label": "<Positive | Neutral | Mixed | Negative>",
  "justification": "<text>",
  "sources_used": ["news", "glassdoor", "jobs", "google"]
}}
"""

    try:
        raw = llm.generate(prompt, max_tokens=400)

        # Gemini sometimes returns markdown → clean JSON
        import json
        result = json.loads(raw.strip("```json").strip("```"))

        return result

    except (ServerError, ClientError) as e:
        log("ERROR", f"Sentiment Gemini failed: {e}", run_id)

        # SAFE fallback (still not hardcoded sentiment)
        return {
            "label": "Neutral",
            "justification": "Sentiment analysis could not be completed due to model unavailability.",
            "sources_used": []
        }
