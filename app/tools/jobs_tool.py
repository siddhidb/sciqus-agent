
from app.tools.serpapi_tool import serpapi_search

JOB_SOURCES = {
    "linkedin": "site:linkedin.com/jobs",
    "glassdoor": "site:glassdoor.co.in/job OR site:glassdoor.com/job",
    "indeed": "site:indeed.com",
    "ambitionbox": "site:ambitionbox.com/jobs",
    "company_site": "careers OR jobs"
}

def fetch_jobs(company: str, serpapi_key: str, per_source_limit: int = 50):
    all_jobs = []
    seen_links = set()

    for source, site_query in JOB_SOURCES.items():
        query = f"{company} jobs {site_query}"

        results = serpapi_search(
            query=query,
            serpapi_key=serpapi_key,
            num_results=per_source_limit
        )

        for r in results:
            link = r.get("link")
            if not link or link in seen_links:
                continue

            seen_links.add(link)

            all_jobs.append({
                "source": source,
                "title": r.get("title"),
                "snippet": r.get("snippet"),
                "link": link
            })

    return {
        "type": "jobs",
        "total_results": len(all_jobs),
        "sources_used": list(JOB_SOURCES.keys()),
        "results": all_jobs
    }
