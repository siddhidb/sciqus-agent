from app.llm.llm_client import generate_text
import json


def judge_answer(query: str, answer: str) -> dict:
    prompt = f"""
You are an impartial evaluator.

Question:
{query}

Answer:
{answer}

Evaluate on a scale of 0 to 1.

Return ONLY JSON:

{{
  "relevance": 0.0,
  "factual_consistency": 0.0,
  "coverage": 0.0,
  "confidence_alignment": 0.0
}}
"""

    raw = generate_text(prompt)

    try:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        return json.loads(raw[start:end])
    except Exception:
        return {
            "relevance": 0.5,
            "factual_consistency": 0.5,
            "coverage": 0.5,
            "confidence_alignment": 0.5
        }
