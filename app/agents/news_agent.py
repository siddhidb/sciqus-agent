
from app.tools.serpapi_tool import serpapi_search
from app.evaluation.metrics import metrics_store


def fetch_news(
    company: str,
    serpapi_key: str,
    run_id: str | None = None
) -> dict:

    if run_id:
        metrics_store.start_agent(run_id, "news_agent")

    try:
        if not serpapi_key:
            return {"news": []}

        queries = [
            f"{company} press release",
            f"site:linkedin.com {company}",
            f"site:{company.replace(' ', '').lower()}.com"
        ]

        news_items = []

        for q in queries:
            resp = serpapi_search(q, num_results=5, api_key=serpapi_key)
            if not resp or resp.get("error"):
                continue

            for r in resp.get("data", []):
                if not r.get("link") or not r.get("snippet"):
                    continue

                news_items.append({
                    "title": r.get("title", "Update"),
                    "summary": r["snippet"],
                    "link": r["link"],
                    "source": "linkedin" if "linkedin.com" in r["link"] else "website"
                })

        if run_id:
            metrics_store.end_agent(run_id, "news_agent", "success")

        return {"news": list({n["link"]: n for n in news_items}.values())}

    except Exception as e:
        if run_id:
            metrics_store.end_agent(run_id, "news_agent", "failed")
        raise e
