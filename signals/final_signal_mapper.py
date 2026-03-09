from .signal_normalizer import normalize_signals


AI_KEYWORDS = [
    "ai",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "llm",
    "neural network"
]

FUNDING_KEYWORDS = [
    "funding",
    "series a",
    "series b",
    "investment",
    "raised",
    "venture capital"
]


def detect_keywords(text_samples, keywords):

    text = " ".join(text_samples).lower()

    for word in keywords:
        if word in text:
            return True

    return False


def map_external_to_internal(external_signals: dict, evidence: dict = None):

    evidence = evidence or {}

    hiring_jobs = evidence.get("Hiring", {}).get("jobs", 0)
    news_articles = evidence.get("News", {}).get("articles", 0)
    glassdoor_reviews = evidence.get("Developer", {}).get("glassdoor_reviews", 0)
    pages = evidence.get("Expansion", {}).get("pages", 0)

    website_text = evidence.get("Technology", {}).get("website_samples", [])

    signals = {}

    # -------------------------
    # Hiring Rule
    # -------------------------

    if hiring_jobs > 7:
        signals["hiring_signal"] = "HIGH"

    elif hiring_jobs > 3:
        signals["hiring_signal"] = "MEDIUM"

    elif hiring_jobs > 0:
        signals["hiring_signal"] = "LOW"

    else:
        signals["hiring_signal"] = external_signals.get("hiring_signal")


    # -------------------------
    # News Sentiment Rule
    # -------------------------

    if news_articles > 5:
        signals["news_sentiment"] = "POSITIVE"

    elif news_articles > 0:
        signals["news_sentiment"] = "MEDIUM"

    else:
        signals["news_sentiment"] = external_signals.get("news_sentiment")


    # -------------------------
    # Developer Signal
    # -------------------------

    if glassdoor_reviews > 15:
        signals["developer_sentiment"] = "POSITIVE"

    elif glassdoor_reviews > 10:
        signals["developer_sentiment"] = "MEDIUM"

    else:
        signals["developer_sentiment"] = external_signals.get("developer_sentiment")


    # -------------------------
    # Expansion Rule
    # -------------------------

    if pages > 3:
        signals["expansion_signal"] = "HIGH"

    elif pages > 2:
        signals["expansion_signal"] = "MEDIUM"

    else:
        signals["expansion_signal"] = external_signals.get("expansion_signal")


    # -------------------------
    # Technology Signal
    # -------------------------

    if detect_keywords(website_text, AI_KEYWORDS):
        signals["tech_maturity"] = "HIGH"

    else:
        signals["tech_maturity"] = external_signals.get("tech_maturity")


    # -------------------------
    # Funding Detection
    # -------------------------

    if detect_keywords(website_text, FUNDING_KEYWORDS):
        signals["funding_signal"] = "HIGH"

    else:
        signals["funding_signal"] = external_signals.get("funding_signal")


    # -------------------------
    # Market Momentum
    # -------------------------

    if hiring_jobs > 10 and news_articles > 5:
        signals["market_momentum"] = "HIGH"

    else:
        signals["market_momentum"] = external_signals.get("market_momentum")


    normalized = normalize_signals(signals)

    return {"signals": normalized}