from app.tools.serpapi_tool import serpapi_search

def fetch_glassdoor_info(company: str, serpapi_key: str):
    queries = [
        f"{company} Glassdoor reviews",
        f"{company} employee reviews",
        f"{company} salary Glassdoor",
        f"{company} interview experience"
    ]

    results_all = []

    for q in queries:
        results = serpapi_search(
            query=q,
            serpapi_key=serpapi_key,
            num_results=50
        )

        for r in results:
            results_all.append({
                "query": q,
                "title": r.get("title"),
                "snippet": r.get("snippet"),
                "link": r.get("link")
            })

    return {
        "type": "glassdoor",
        "results": results_all
    }
