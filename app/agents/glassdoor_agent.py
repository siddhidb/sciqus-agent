
from app.tools.serpapi_tool import serpapi_search


def fetch_glassdoor_info(company: str, serpapi_key: str) -> dict:
    """
    Glassdoor-like review extractor via Google/SerpAPI
    """

    queries = [
        f"{company} Glassdoor reviews",
        f"{company} employee salary culture",
        f"{company} work culture reviews"
    ]

    reviews = []

    for q in queries:
        resp = serpapi_search(q, num_results=8, api_key=serpapi_key)
        if resp.get("error"):
            continue

        for r in resp.get("data", []):
            if not r.get("link"):
                continue

            reviews.append({
                "title": r.get("title") or "Employee Review",
                "summary": r.get("snippet") or "No summary available",
                "link": r.get("link")
            })

    # dedupe by link
    unique = {r["link"]: r for r in reviews}

    final_reviews = list(unique.values())

    return {
        "reviews": final_reviews,
        "signals": {
            "review_count": len(final_reviews)
        }
    }
