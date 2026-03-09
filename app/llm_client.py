
# import os
# from groq import Groq

# client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# def generate_text(prompt: str) -> str:
#     if not prompt or len(prompt.strip()) < 10:
#         raise ValueError("Prompt too short")

#     response = client.chat.completions.create(
#         model="llama-3.1-8b-instant",  # ✅ SUPPORTED
#         messages=[
#             {"role": "system", "content": "You are a professional business analyst."},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.2,
#         max_tokens=900,
#     )

#     return response.choices[0].message.content.strip()
import os
import json
import re
from dotenv import load_dotenv
from groq import Groq
from typer import clear

# ============================================
# LOAD ENV
# ============================================
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env")

client = Groq(api_key=GROQ_API_KEY)

# ============================================
# MODEL CONFIG
# ============================================
MODELS = {
    "signals": "llama-3.1-8b-instant",
    "summary": "llama-3.1-8b-instant",
    "analysis": "llama-3.1-8b-instant"
}
# ===========================================
# CORE LLM FUNCTION
# ============================================
def run_llm(
    prompt: str,
    task: str = "signals",
    temperature: float = 0,
    max_tokens: int = 900,
    system_prompt: str | None = None,
) -> str:
    """
    Universal LLM runner for Sciqus multi-agent system.
    """

    if not prompt or len(prompt.strip()) < 5:
        return '{"error":"Prompt too short"}'

    model = MODELS.get(task, MODELS["signals"])

    if system_prompt is None:
        system_prompt = "You are a professional enterprise business intelligence analyst."

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ],
        temperature=temperature,
        max_tokens=max_tokens,
    )

    return response.choices[0].message.content.strip()


# ============================================
# SAFE JSON PARSER
# ============================================
def run_llm_json(prompt: str, task: str = "signals", **kwargs):
    """
    Run LLM and safely parse JSON output.
    """

    text = run_llm(prompt, task=task, **kwargs)

    try:
        return json.loads(text)
    except:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except:
                pass

    return {"error": "JSON parsing failed", "raw": text}


# ============================================
# QUICK TEST FUNCTION
# ============================================
def test_llm():
    prompt = "Summarize why AI helps in company research."

    print("\n--- SIGNAL MODEL ---")
    print(run_llm(prompt, task="signals")[:300])

    print("\n--- SUMMARY MODEL ---")
    print(run_llm(prompt, task="summary")[:300])

    print("\n--- ANALYSIS MODEL ---")
    print(run_llm(prompt, task="analysis")[:300])


if __name__ == "__main__":
    test_llm()