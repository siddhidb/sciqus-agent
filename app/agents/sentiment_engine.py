from app.agents.sentiment_rules import (
    POSITIVE_KEYWORDS,
    NEGATIVE_KEYWORDS,
    NEUTRAL_KEYWORDS
)

def classify_sentiment(texts: list[str]) -> dict:
    score = {"positive": 0, "negative": 0, "neutral": 0}

    for text in texts:
        t = text.lower()

        for kw in POSITIVE_KEYWORDS:
            if kw in t:
                score["positive"] += 1

        for kw in NEGATIVE_KEYWORDS:
            if kw in t:
                score["negative"] += 1

        for kw in NEUTRAL_KEYWORDS:
            if kw in t:
                score["neutral"] += 1

    # Decision logic
    if score["positive"] > score["negative"]:
        sentiment = "Positive"
    elif score["negative"] > score["positive"]:
        sentiment = "Negative"
    elif score["positive"] > 0 and score["negative"] > 0:
        sentiment = "Mixed"
    elif score["neutral"] > 0:
        sentiment = "Neutral"
    else:
        sentiment = "Low-Visibility"

    return {
        "sentiment": sentiment,
        "signals": score
    }
