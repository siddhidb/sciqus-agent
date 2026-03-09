import json
import langextract as lx


SCHEMA = {
    "hiring_signal": str,
    "expansion_signal": str,
    "news_sentiment": str,
    "tech_maturity": str,
    "developer_sentiment": str,
    "funding_signal": str,
    "market_momentum": str,
}


def extract_structured_signals(evidence: dict):
    """
    Convert evidence dict → structured signal categories
    using LangExtract.
    """

    # LangExtract expects text input
    text = json.dumps(evidence)

    result = lx.extract(
        text,
        schema=SCHEMA
    )

    return result