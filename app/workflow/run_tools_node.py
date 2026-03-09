import os
from dotenv import load_dotenv

from app.tools.jobs_tool import fetch_jobs
from app.tools.news_tool import fetch_news
from app.tools.glassdoor_tool import fetch_glassdoor_info
from app.tools.google_tool import fetch_google
from app.tools.adzuna_jobs_tool import adzuna_jobs_tool

from app.storage.raw_db import save_raw_data

load_dotenv()


def run_tools_node(state):

    company = state["company"]
    serpapi_key = os.getenv("SERPAPI_KEY")

    tool_results = {}

    tool_results["jobs"] = fetch_jobs(company, serpapi_key)
    tool_results["news"] = fetch_news(company, serpapi_key)
    tool_results["glassdoor"] = fetch_glassdoor_info(company, serpapi_key)
    tool_results["google"] = fetch_google(company, serpapi_key)
    tool_results["adzuna"] = adzuna_jobs_tool(company)

    # save raw data
    save_raw_data(company, tool_results)

    return {
        "company": company,
        "tool_results": tool_results
    }