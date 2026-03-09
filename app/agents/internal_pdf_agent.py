
import os
import json
from docx import Document
from app.utils.pdf_reader import read_pdf
from app.llm.llm_client import run_llm
from signals.signal_normalizer import normalize_signals


# -----------------------------
# DOCX READER
# -----------------------------
def read_docx(path: str) -> str:
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())


# -----------------------------
# TXT READER
# -----------------------------
def read_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


# -----------------------------
# SAFE JSON PARSER
# -----------------------------
def safe_json(response: str):
    try:
        return json.loads(response)
    except Exception:
        try:
            start = response.index("{")
            end = response.rindex("}") + 1
            return json.loads(response[start:end])
        except Exception:
            return {"error": "JSON parsing failed", "raw_text": response}


# -----------------------------
# MAIN FUNCTION
# -----------------------------
def extract_internal_signals(file_path: str):

    if not os.path.exists(file_path):
        return {"error": f"File not found: {file_path}"}

    try:
        ext = file_path.lower()

        # ---------- READ FILE ----------
        if ext.endswith(".pdf"):
            text = read_pdf(file_path)
        elif ext.endswith(".docx"):
            text = read_docx(file_path)
        elif ext.endswith(".txt"):
            text = read_txt(file_path)
        else:
            return {"error": "Only PDF, DOCX, TXT supported"}

        if not text.strip():
            return {"error": "File has no readable text"}

        # ---------- PROMPT ----------
        prompt = f"""
You are a senior account intelligence analyst.

From this internal report extract categorized signals.

Return STRICT JSON in this EXACT format:

{{
 "crm_purchase_status": {{"category": "High", "reason": "1-line explanation"}},
 "engagement_level": {{"category": "High", "reason": "1-line explanation"}},
 "support_risk": {{"category": "Low", "reason": "1-line explanation"}},
 "competitor_pressure": {{"category": "Moderate", "reason": "1-line explanation"}},
 "renewal_outlook": {{"category": "Stable", "reason": "1-line explanation"}},
 "adoption_level": {{"category": "Moderate", "reason": "1-line explanation"}}
}}

Rules:
- Return ONLY valid JSON.
- No text before or after JSON.
- If info missing → use category "Unknown".

Allowed categories:
Very High / High / Moderate / Low
Positive / Neutral / Negative
Stable / Improving / Declining / Unknown

Document:
{text[:6000]}
"""

        # ---------- LLM ----------
        response = run_llm(prompt)

        # DEBUG
        print("\n==============================")
        print("DEBUG LMM RESPONSE")
        print("==============================")
        print(response)

        raw_signals = safe_json(response)

        # ---------- ENSURE ALL FIELDS EXIST ----------
        EXPECTED_FIELDS = [
            "crm_purchase_status",
            "engagement_level",
            "support_risk",
            "competitor_pressure",
            "renewal_outlook",
            "adoption_level"
        ]

        for field in EXPECTED_FIELDS:
            raw_signals.setdefault(field, {"category": "Unknown"})

        # ---------- NORMALIZE ----------
        normalized = normalize_signals(raw_signals)

        return {
            "raw": raw_signals,
            "normalized": normalized
        }

    except Exception as e:
        return {"error": str(e)}