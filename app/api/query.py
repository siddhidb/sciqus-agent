
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Optional, Any

from app.graphs.workflow import build_graph
from app.graphs.state import SciqusState


from app.agents.google_agent import google_agent
from app.agents.news_agent import news_agent
from app.agents.job_agent import job_agent
from app.agents.glassdoor_agent import glassdoor_agent
from app.agents.confidence_agent import confidence_agent

router = APIRouter()


# =========================
# Helpers
# =========================
def require_api_key(api_keys: Optional[Dict[str, str]], key: str):
    if not api_keys or key not in api_keys:
        raise HTTPException(
            status_code=400,
            detail=f"{key} is required for this operation"
        )


# =========================
# Schemas
# =========================
class QueryRequest(BaseModel):
    company: str
    query: Optional[str] = None
    mode: str = "analysis"
    api_keys: Optional[Dict[str, str]] = None


class QueryResponse(BaseModel):
    mode: str
    company: str
    answer: Any
    confidence_score: Optional[int] = None
    confidence_justification: Optional[str] = None
    sources: Optional[Any] = None


# =========================
# Endpoint
# =========================
@router.post("/query", response_model=QueryResponse)
def run_query(req: QueryRequest):

    mode = req.mode.lower()
    company = req.company

    # shared state
    state: SciqusState = {
        "company": company,
        "query": req.query or "",
        "api_keys": req.api_keys or {}
    }

    # --------------------------------------------------
    # GOOGLE
    # --------------------------------------------------
    if mode == "google":
        require_api_key(req.api_keys, "SERPAPI_KEY")
        state = google_agent(state)
        return {
            "mode": "google",
            "company": company,
            "answer": "Google search data collected",
            "sources": state.get("google_results", [])
        }

    # --------------------------------------------------
    # NEWS
    # --------------------------------------------------
    if mode == "news":
        require_api_key(req.api_keys, "SERPAPI_KEY")
        state = news_agent(state)
        return {
            "mode": "news",
            "company": company,
            "answer": "News articles collected",
            "sources": state.get("news_results", [])
        }

    # --------------------------------------------------
    # JOBS
    # --------------------------------------------------
    if mode == "jobs":
        require_api_key(req.api_keys, "SERPAPI_KEY")
        state = job_agent(state)
        return {
            "mode": "jobs",
            "company": company,
            "answer": "Job listings collected",
            "sources": state.get("jobs_results", [])
        }

    # --------------------------------------------------
    # GLASSDOOR
    # --------------------------------------------------
    if mode == "glassdoor":
        require_api_key(req.api_keys, "SERPAPI_KEY")
        state = glassdoor_agent(state)
        return {
            "mode": "glassdoor",
            "company": company,
            "answer": "Employee reviews collected",
            "sources": state.get("glassdoor_results", [])
        }

    # --------------------------------------------------
    # CONFIDENCE ONLY
    # --------------------------------------------------
    if mode == "confidence":
        require_api_key(req.api_keys, "SERPAPI_KEY")

        state = google_agent(state)
        state = news_agent(state)
        state = job_agent(state)
        state = glassdoor_agent(state)
        state = confidence_agent(state)

        return {
            "mode": "confidence",
            "company": company,
            "answer": "Confidence score calculated",
            "confidence_score": state.get("confidence_score"),
            "confidence_justification": state.get("confidence_justification")
        }

    # --------------------------------------------------
    # FULL ANALYSIS (LLM)
    # --------------------------------------------------
    if mode == "analysis":
        require_api_key(req.api_keys, "SERPAPI_KEY")
        require_api_key(req.api_keys, "GROQ_API_KEY")

        graph = build_graph()
        state = graph.invoke(state)

        return {
            "mode": "analysis",
            "company": company,
            "answer": state.get("final_summary"),
            "confidence_score": state.get("confidence_score"),
            "confidence_justification": state.get("confidence_justification"),
            "sources": {
                "google": state.get("google_results"),
                "news": state.get("news_results"),
                "jobs": state.get("jobs_results"),
                "glassdoor": state.get("glassdoor_results")
            }
        }

    raise HTTPException(status_code=400, detail="Invalid mode")
