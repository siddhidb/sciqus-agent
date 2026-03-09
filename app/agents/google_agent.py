
from app.tools.serpapi_tool import serpapi_search
from app.evaluation.metrics import metrics_store


def fetch_google_company_info(
    company: str,
    serpapi_key: str,
    run_id: str | None = None
) -> dict:
    """
    Google / SerpAPI based company overview agent
    """

    if run_id:
        metrics_store.start_agent(run_id, "fetch_google_company_info")

    try:
        result = {
            "company_name": company,
            "summary": "",
            "what_it_does": [],
            "products_services": [],
            "official_website": None,
            "external_links": [],
            "signals": {
                "has_website": False,
                "has_services_info": False,
                "has_multiple_sources": False
            }
        }

        queries = [
            f"{company} company overview",
            f"What does {company} do",
            f"{company} products and services",
            f"{company} official website"
        ]

        for q in queries:
            resp = serpapi_search(query=q, num_results=8, api_key=serpapi_key)
            if resp.get("error"):
                continue

            for r in resp.get("data", []):
                snippet = r.get("snippet") or ""
                title = r.get("title") or ""
                link = r.get("link") or ""

                text = snippet or title
                if len(text) < 20:
                    continue

                result["what_it_does"].append(text)

                if any(k in text.lower() for k in ["service", "solution", "product", "platform"]):
                    result["products_services"].append(text)
                    result["signals"]["has_services_info"] = True

                if link:
                    result["external_links"].append(link)
                    if (
                        not result["official_website"]
                        and company.lower().replace(" ", "") in link.lower().replace(" ", "")
                    ):
                        result["official_website"] = link
                        result["signals"]["has_website"] = True

        result["what_it_does"] = list(set(result["what_it_does"]))
        result["products_services"] = list(set(result["products_services"]))
        result["external_links"] = list(set(result["external_links"]))
        result["signals"]["has_multiple_sources"] = len(result["external_links"]) >= 3

        if result["what_it_does"]:
            result["summary"] = result["what_it_does"][0]

        if run_id:
            metrics_store.end_agent(run_id, "google_agent", "success")

        return result

    except Exception as e:
        if run_id:
            metrics_store.end_agent(run_id, "google_agent", "failed")
        raise e

    print("GOOGLE QUERY =", query)
    print("API URL =", url)
    print("RAW RESPONSE =", response.text[:500])