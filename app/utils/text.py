import re


def normalize_text(text: str) -> str:
    """
    Normalizes text for intent extraction and scoring.
    - lowercase
    - remove punctuation
    - collapse whitespace
    """
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text
