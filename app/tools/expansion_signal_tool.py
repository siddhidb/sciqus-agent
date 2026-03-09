from app.tools.company_scraper_tool import company_scraper_tool

def expansion_signal(company_url: str):
    """
    MCP Tool Wrapper for company expansion scraping
    """
    return company_scraper_tool(company_url=company_url)
