import requests
from app.config.settings import (
    ADZUNA_APP_ID,
    ADZUNA_APP_KEY,
    ADZUNA_COUNTRY
)

BASE_URL = "https://api.adzuna.com/v1/api/jobs"

def adzuna_jobs_tool(company: str, page: int = 1, results_per_page: int = 20):
    """
    MCP Tool: Fetch job postings from Adzuna for a company
    Uses env-only credentials
    """
    url = f"{BASE_URL}/{ADZUNA_COUNTRY}/search/{page}"

    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "what": company,
        "results_per_page": results_per_page,
        "content-type": "application/json"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    # Normalize minimal output for agents
    jobs = []
    for r in data.get("results", []):
        jobs.append({
            "title": r.get("title"),
            "company": r.get("company", {}).get("display_name"),
            "location": r.get("location", {}).get("display_name"),
            "created": r.get("created"),
            "redirect_url": r.get("redirect_url")
        })

    # return {
    #     "source": "adzuna",
    #     "job_count": data.get("count", 0),
    #     "results": jobs
    # }
    return {
        "source": "adzuna",
        "type": "jobs",
        "status": "success" if jobs else "no_results",
        "job_count": data.get("count", 0),
        "results": jobs,
        "note": (
            "Active job postings found"
            if jobs
            else "No active job postings found for this company"
        )
    }
