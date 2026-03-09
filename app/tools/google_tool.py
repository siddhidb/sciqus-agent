from app.tools.serpapi_tool import serpapi_search

def fetch_google(company: str, serpapi_key: str):
    query = f"{company} company overview"

    results = serpapi_search(
        query=query,
        serpapi_key=serpapi_key,
        num_results=50
    )

    return {
        "type": "google",
        "results": results
    }
