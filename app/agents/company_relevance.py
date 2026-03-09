import re

def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", text.lower())

def tokenize(name: str):
    return [t for t in normalize(name).split() if len(t) > 2]

def company_relevance_score(result, company_name: str):
    title = normalize(result.get("title", ""))
    snippet = normalize(result.get("snippet", ""))
    text = f"{title} {snippet}"

    company = normalize(company_name)
    tokens = tokenize(company_name)

    score = 0

    # 1️⃣ Exact company match
    if company in text:
        score += 50

    # 2️⃣ Token match
    score += min(30, sum(1 for t in tokens if t in text) * 10)

    # 3️⃣ Business suffix alignment
    suffixes = ["infotech", "technologies", "tech", "software", "services"]
    if any(s in company for s in suffixes):
        if any(s in text for s in suffixes):
            score += 10
        else:
            score -= 10

    # 4️⃣ Penalize wrong industries
    wrong_domains = ["oncology", "biotech", "pharma", "cancer", "clinical"]
    if any(w in text for w in wrong_domains):
        score -= 25

    return max(0, min(100, score))
