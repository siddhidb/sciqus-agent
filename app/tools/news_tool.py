

from serpapi.google_search import GoogleSearch
import os
from dotenv import load_dotenv
load_dotenv(override=True)

def fetch_news(company: str, serpapi_key: str = None):

    serpapi_key = serpapi_key or os.getenv("SERPAPI_KEY")

    params = {
        "engine": "google",
        "q": f"{company} news",
        "tbm": "nws",
        "api_key": serpapi_key
    }

    search = GoogleSearch(params)
    data = search.get_dict()

    news = data.get("news_results", [])

    results = []
    for r in news:
        results.append({
            "title": r.get("title"),
            "snippet": r.get("snippet"),
            "link": r.get("link")
        })

    print("📰 NEWS RESULTS FOUND:", len(results))

    return {
        "type": "news",
        "results": results
    }