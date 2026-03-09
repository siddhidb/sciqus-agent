
from app.tools.serpapi_tool import serpapi_search
from app.evaluation.metrics import metrics_store


JOB_KEYWORDS = [
    "engineer", "developer", "intern", "manager",
    "analyst", "consultant", "architect", "lead",
    "designer", "tester", "qa", "data", "ai"
]


def fetch_jobs(
    company: str,
    serpapi_key: str,
    run_id: str | None = None
) -> dict:

    if run_id:
        metrics_store.start_agent(run_id, "job_agent")

    try:
        queries = [
            f"{company} hiring",
            f"{company} careers",
            f"site:linkedin.com/jobs {company}",
            f"site:naukri.com {company} jobs",
            f"site:indeed.com {company}"
        ]

        jobs = []

        for q in queries:
            resp = serpapi_search(query=q, num_results=8, api_key=serpapi_key)
            if resp.get("error"):
                continue

            for r in resp.get("data", []):
                title = r.get("title") or ""
                snippet = r.get("snippet") or ""
                link = r.get("link")

                if not title or not snippet or not link:
                    continue

                if not any(k in f"{title} {snippet}".lower() for k in JOB_KEYWORDS):
                    continue

                jobs.append({
                    "role": title,
                    "summary": snippet,
                    "experience": "Senior" if "senior" in title.lower() else "Experienced",
                    "location": "India",
                    "source": "linkedin" if "linkedin" in link else "job_portal",
                    "link": link
                })

            if len(jobs) >= 10:
                break

        unique = {j["link"]: j for j in jobs}
        final_jobs = list(unique.values())

        if run_id:
            metrics_store.end_agent(run_id, "job_agent", "success")

        return {
            "jobs": final_jobs,
            "signals": {
                "is_hiring": len(final_jobs) > 0,
                "job_count": len(final_jobs),
                "sources": list(set(j["source"] for j in final_jobs))
            }
        }

    except Exception as e:
        if run_id:
            metrics_store.end_agent(run_id, "job_agent", "failed")
        raise e
