
from serpapi.google_search import GoogleSearch

def serpapi_search(query: str, serpapi_key:  str = None, num_results: int = 50):
    if not serpapi_key:
        raise ValueError("SERPAPI key is required")

    params = {
        "engine": "google",
        "q": query,
        "api_key": serpapi_key,
        "num": num_results
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    organic = results.get("organic_results", [])

    extracted = []
    for r in organic[:num_results]:
        extracted.append({
            "title": r.get("title"),
            "snippet": r.get("snippet"),
            "link": r.get("link")
        })

    return extracted
