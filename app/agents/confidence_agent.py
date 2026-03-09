import re
from urllib.parse import urlparse
from collections import Counter
from app.utils.logger import log

TRUSTED_DOMAINS = [
    "linkedin.com",
    "glassdoor.com",
    "indeed.com",
    "crunchbase.com",
    "reuters.com",
    "forbes.com",
    "economictimes.com",
    "business-standard.com",
    "livemint.com"
]


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", text.lower())


def extract_domain(url: str) -> str:
    try:
        return urlparse(url).netloc.lower()
    except Exception:
        return ""


def keyword_overlap(texts):
    words = []
    for t in texts:
        words.extend(normalize(t).split())
    return Counter(words)


def confidence_scoring_agent(
    tool_results: dict,
    company_name: str,
    run_id: str
):
    log("CONFIDENCE", "Calculating confidence score", run_id)

    if not tool_results:
        return {
            "score": 0,
            "breakdown": {},
            "explanation": "No data available to evaluate confidence."
        }

    company = normalize(company_name or "")

    company_match = 0
    source_credibility = 0
    completeness = 0
    noise_hits = 0
    trusted_hits = 0
    headlines = []

    for tool, payload in tool_results.items():
        results = payload.get("results", [])

        for r in results:
            title = normalize(r.get("title", ""))
            snippet = normalize(r.get("snippet", ""))
            link = r.get("link", "")

            combined = f"{title} {snippet}"

            if company and company in combined:
                company_match += 2
            elif company and any(w in combined for w in company.split()):
                company_match += 1
            else:
                noise_hits += 1

            domain = extract_domain(link)
            if any(td in domain for td in TRUSTED_DOMAINS):
                trusted_hits += 1

            if r.get("title") and r.get("snippet") and r.get("link"):
                completeness += 1

            headlines.append(title)

    company_match = min(30, company_match)
    source_credibility = min(25, trusted_hits * 5)
    completeness = min(10, completeness)

    repeated = [
        w for w, c in keyword_overlap(headlines).items() if c >= 2
    ]

    consistency = 20 if len(repeated) >= 5 else 10 if len(repeated) >= 3 else 0
    noise = 15 if noise_hits == 0 else 7 if noise_hits <= 2 else 0

    total = (
        company_match
        + source_credibility
        + consistency
        + noise
        + completeness
    )

    total = max(0, min(100, total))

    explanation = (
        "High confidence: strong agreement across multiple trusted sources."
        if total >= 75 else
        "Moderate confidence: partial agreement or limited data."
        if total >= 50 else
        "Low confidence: sparse or inconsistent public data."
    )

    return {
        "score": total,
        "breakdown": {
            "company_match": company_match,
            "source_credibility": source_credibility,
            "consistency": consistency,
            "noise": noise,
            "completeness": completeness
        },
        "explanation": explanation
    }
