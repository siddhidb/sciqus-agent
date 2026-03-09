import os
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed

from app.tools.company_scraper_tool import company_scraper_tool
from app.tools.jobs_tool import fetch_jobs
from app.tools.news_tool import fetch_news
from app.tools.glassdoor_tool import fetch_glassdoor_info
from app.tools.google_tool import fetch_google
from app.tools.adzuna_jobs_tool import adzuna_jobs_tool

load_dotenv()


def count_results(result):

    if not result:
        return 0

    if isinstance(result, dict):

        if "results" in result:
            return len(result["results"])

        if "job_count" in result:
            return result["job_count"]

    return 0


def tools_parallel_node(state):

    company = state["company"]
    serpapi_key = os.getenv("SERPAPI_KEY")

    print(f"\n🚀 Running tools for company: {company}")

    tasks = {
        "jobs": lambda: fetch_jobs(company, serpapi_key),
        "news": lambda: fetch_news(company, serpapi_key),
        "glassdoor": lambda: fetch_glassdoor_info(company, serpapi_key),
        "google": lambda: fetch_google(company, serpapi_key),
        "adzuna": lambda: adzuna_jobs_tool(company),
        "company_site": lambda: company_scraper_tool(
            state.get("company_url", "")
        )
    }
    tool_results = {}

    with ThreadPoolExecutor(max_workers=5) as executor:

        future_to_tool = {
            executor.submit(func): name
            for name, func in tasks.items()
        }

        for future in as_completed(future_to_tool):

            tool_name = future_to_tool[future]

            try:
                result = future.result()

                tool_results[tool_name] = result

                result_count = count_results(result)

                print(f"✅ {tool_name} tool finished → {result_count} results found")

            except Exception as e:

                print(f"❌ {tool_name} tool failed → {e}")

                tool_results[tool_name] = {
                    "results": [],
                    "error": str(e)
                }

    print("✔ All tools completed\n")

    return {
        "company": company,
        "company_url": state.get("company_url"),
        "tool_results": tool_results
    }