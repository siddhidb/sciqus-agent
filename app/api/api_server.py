from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import os

from app.agents.analysis_agent import analysis_agent
from app.llm.groq_llm import GroqLLM

# -------------------------------
# FastAPI App
# -------------------------------
app = FastAPI(
    title="Sciqus Agentic AI",
    description="Memory-aware multi-agent system",
    version="1.0"
)

# -------------------------------
# Health Check
# -------------------------------
@app.get("/")
def home():
    return {"status": "Sciqus Agentic AI running"}

# -------------------------------
# Request Schema
# -------------------------------
class AnalyzeRequest(BaseModel):
    company: str
    query: str
    groq_api_key: Optional[str] = None

# -------------------------------
# Analyze Endpoint
# -------------------------------
@app.post("/analyze")
def analyze(req: AnalyzeRequest):
    api_key = req.groq_api_key or os.getenv("GROQ_API_KEY")

    if not api_key:
        return {"error": "Groq API key is required"}

    llm = GroqLLM(api_key=api_key)

    result = analysis_agent(
        company=req.company,
        query=req.query,
        llm=llm
    )

    return result
