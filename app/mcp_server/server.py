from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.tools.google_tool import fetch_google
from app.tools.news_tool import fetch_news
from app.tools.jobs_tool import fetch_jobs
from app.tools.glassdoor_tool import fetch_glassdoor_info
from app.tools.company_scraper_tool import company_scraper_tool
from app.tools.builtwith_tool import builtwith_tool

app = FastAPI(title="MCP Server")

class ToolRequest(BaseModel):
    tool: str
    company: str
    serpapi_key: str


# 🔹 Tool registry (clean + scalable)
TOOL_REGISTRY = {
    "google": fetch_google,
    "news": fetch_news,
    "jobs": fetch_jobs,
    "glassdoor": fetch_glassdoor_info,
    "company_scraper_tool": company_scraper_tool,
    "builtwith": builtwith_tool
}


@app.post("/tools/call")
def call_tool(req: ToolRequest):
    if req.tool not in TOOL_REGISTRY:
        raise HTTPException(status_code=400, detail="Unknown tool")

    try:
        tool_fn = TOOL_REGISTRY[req.tool]
        return tool_fn(req.company, req.serpapi_key)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
