from app.tools.company_scraper_tool import company_scraper_tool
from app.tools.adzuna_jobs_tool import adzuna_jobs_tool
from app.mcp_client.mcp_client import call_mcp_tool
from app.tools.builtwith_tool import builtwith_tool
from app.tools.hn_forum_tool import hn_forum_tool
def execute_tool(tool_name, company, serpapi_key=None):
    """
    Executes ONLY the tool requested by unified agent
    """

    if tool_name == "expansion_signal":
        return company_scraper_tool(
            company_url=f"https://{company.lower().replace(' ', '')}.com"
        )

    if tool_name == "adzuna_expansion":
        return adzuna_jobs_tool(company)

    if tool_name == "builtwith":                            
        return builtwith_tool(
            url=f"https://{company.lower().replace(' ', '')}.com"
        )
    if tool_name == "hacker_news":
        return hn_forum_tool(company)

    if tool_name in ["jobs", "news", "google", "glassdoor"]:
        return call_mcp_tool(
            tool_name=tool_name,
            company=company,
            serpapi_key=serpapi_key
        )

    raise ValueError(f"Unknown tool requested: {tool_name}")
