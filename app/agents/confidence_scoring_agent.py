
# import re
# from urllib.parse import urlparse
# from collections import Counter
# from app.utils.logger import log


# # ==============================
# # TRUSTED SOURCES
# # ==============================
# TRUSTED_DOMAINS = [
#     "linkedin.com",
#     "glassdoor.com",
#     "indeed.com",
#     "moneycontrol.com",
#     "crunchbase.com",
#     "economictimes.com",
#     "business-standard.com",
#     "livemint.com",
#     "forbes.com",
#     "reuters.com",
# ]


# # ==============================
# # HELPERS
# # ==============================
# def normalize(text: str) -> str:
#     return re.sub(r"[^a-z0-9 ]", "", text.lower())


# def extract_domain(url: str) -> str:
#     try:
#         return urlparse(url).netloc.lower()
#     except Exception:
#         return ""


# def keyword_overlap(texts):
#     words = []
#     for t in texts:
#         words.extend(normalize(t).split())
#     return Counter(words)


# # ==============================
# # 🔥 NORMALIZE MCP TOOL OUTPUTS
# # ==============================
# def normalize_tool_results(tool_results):
#     """
#     Converts different MCP / provider formats into:
#     [
#       { "results": [ {title, snippet, link}, ... ] }
#     ]
#     """

#     normalized = []

#     for group in tool_results or []:
#         # Case 1: already normalized
#         if "results" in group and isinstance(group["results"], list):
#             normalized.append(group)
#             continue

#         # Case 2: Google SERP API
#         if "organic_results" in group:
#             normalized.append({"results": group["organic_results"]})
#             continue

#         # Case 3: News agent
#         if "news_results" in group:
#             normalized.append({"results": group["news_results"]})
#             continue

#         # Case 4: Custom google key
#         if "google_results" in group:
#             normalized.append({"results": group["google_results"]})
#             continue

#     return normalized


# # ==============================
# # 🎯 CONFIDENCE SCORING AGENT
# # ==============================
# def confidence_scoring_agent(tool_results, company_name: str, run_id: str):
#     log("CONFIDENCE", "Calculating confidence score", run_id)

#     # Normalize tool outputs FIRST
#     tool_results = normalize_tool_results(tool_results)

#     # Flatten all results
#     all_results = [
#         r
#         for group in tool_results
#         for r in group.get("results", [])
#     ]

#     # --------------------------
#     # NO DATA ≠ ZERO CONFIDENCE
#     # --------------------------
#     if not all_results:
#         log("CONFIDENCE", "No structured tool data available", run_id)

#         return {
#             "score": 25,
#             "breakdown": {
#                 "company_match": 0,
#                 "source_credibility": 0,
#                 "consistency": 0,
#                 "noise": 0,
#                 "completeness": 0,
#             },
#             "explanation": (
#                 "Low confidence due to limited publicly available structured data. "
#                 "This typically indicates a small or low-visibility company rather "
#                 "than negative or misleading information."
#             ),
#         }

#     # ==============================
#     # SCORING LOGIC
#     # ==============================
#     company = normalize(company_name)

#     company_match = 0
#     trusted_hits = 0
#     completeness = 0
#     noise_hits = 0
#     headlines = []

#     for r in all_results:
#         title = normalize(r.get("title", ""))
#         snippet = normalize(r.get("snippet", ""))
#         link = r.get("link", "")

#         combined = f"{title} {snippet}"

#         # Company relevance
#         if company and company in combined:
#             company_match += 2
#         elif company and any(w in combined for w in company.split()):
#             company_match += 1
#         else:
#             noise_hits += 1

#         # Source credibility
#         domain = extract_domain(link)
#         if any(td in domain for td in TRUSTED_DOMAINS):
#             trusted_hits += 1

#         # Completeness
#         if r.get("title") and r.get("snippet") and r.get("link"):
#             completeness += 1

#         headlines.append(title)

#     # ==============================
#     # WEIGHTED SCORING
#     # ==============================
#     company_match = min(30, company_match)
#     source_credibility = min(25, trusted_hits * 5)
#     completeness = min(10, completeness)

#     repeated = [
#         w for w, c in keyword_overlap(headlines).items() if c >= 2
#     ]
#     consistency = 20 if len(repeated) >= 5 else 10 if len(repeated) >= 3 else 0
#     noise = 15 if noise_hits == 0 else 7 if noise_hits <= 2 else 0

#     total = (
#         company_match
#         + source_credibility
#         + consistency
#         + noise
#         + completeness
#     )
#     total = max(0, min(100, total))

#     # ==============================
#     # EXPLANATION
#     # ==============================
#     if total >= 75:
#         explanation = (
#             "High confidence: information consistently matches the company "
#             "across multiple trusted sources with minimal ambiguity."
#         )
#     elif total >= 50:
#         explanation = (
#             "Moderate confidence: some ambiguity exists, but multiple signals "
#             "support the company identity."
#         )
#     else:
#         explanation = (
#             "Low confidence: limited or inconsistent public data creates "
#             "uncertainty, though no negative signals are implied."
#         )

#     return {
#         "score": total,
#         "breakdown": {
#             "company_match": company_match,
#             "source_credibility": source_credibility,
#             "consistency": consistency,
#             "noise": noise,
#             "completeness": completeness,
#         },
#         "explanation": explanation,
#     }
def confidence_scoring_agent(tool_results: dict, company_name: str, run_id: str):
    log("CONFIDENCE", "Calculating dynamic confidence score", run_id)

    if not tool_results:
        return {
            "score": 20,
            "breakdown": {},
            "explanation": "No structured public data available."
        }

    company = normalize(company_name or "")

    total_items = 0
    matched_items = 0
    trusted_hits = 0
    completeness_hits = 0
    noise_hits = 0
    tools_with_data = 0
    headlines = []

    # ----------------------------------
    # FLATTEN TOOL RESULTS (DICT SAFE)
    # ----------------------------------
    for tool, payload in tool_results.items():
        results = payload.get("results", [])
        if not results:
            continue

        tools_with_data += 1

        for r in results:
            total_items += 1

            title = normalize(r.get("title", ""))
            snippet = normalize(r.get("snippet", ""))
            link = r.get("link", "")

            combined = f"{title} {snippet}"

            # Relevance
            if company and company in combined:
                matched_items += 1.5
            elif company and any(w in combined for w in company.split()):
                matched_items += 0.5
            else:
                noise_hits += 1

            # Credibility
            domain = extract_domain(link)
            if any(td in domain for td in TRUSTED_DOMAINS):
                trusted_hits += 1

            # Completeness
            if title and snippet and link:
                completeness_hits += 1

            if title:
                headlines.append(title)

    # ----------------------------------
    # DYNAMIC SCORING (CONTENT-DRIVEN)
    # ----------------------------------

    # 1️⃣ Coverage – how many tools gave data
    coverage = min(20, tools_with_data * 5)

    # 2️⃣ Relevance – how much content matches company
    relevance_ratio = matched_items / max(1, total_items)
    relevance = min(30, int(relevance_ratio * 40))

    # 3️⃣ Credibility – trusted sources
    credibility_ratio = trusted_hits / max(1, total_items)
    credibility = min(20, int(credibility_ratio * 30))

    # 4️⃣ Consistency – repeated themes
    repeated_terms = [
        w for w, c in keyword_overlap(headlines).items() if c >= 2
    ]
    consistency = min(15, len(repeated_terms) * 3)

    # 5️⃣ Noise penalty
    noise_penalty = min(15, noise_hits * 2)

    # ----------------------------------
    # FINAL SCORE
    # ----------------------------------
    score = (
        coverage
        + relevance
        + credibility
        + consistency
        - noise_penalty
    )
    score = max(0, min(100, int(score)))

    explanation = (
        "Confidence is dynamically calculated based on how much relevant, "
        "credible, and consistent public information was found for this company. "
        "Lower scores usually indicate limited digital footprint rather than risk."
    )

    return {
        # 🔥 UI USES THIS DIRECTLY
        "score": score,

        # 🔍 Inspector / Confidence tab
        "breakdown": {
            "coverage": coverage,
            "relevance": relevance,
            "credibility": credibility,
            "consistency": consistency,
            "noise_penalty": noise_penalty,
            "items_analyzed": total_items,
            "tools_with_data": tools_with_data
        },

        "explanation": explanation
    }
