from fastapi import APIRouter
from fastapi.responses import StreamingResponse
import json
import time

from app.agents.mcp_orchestrator import run_agentic_flow
from app.agents.final_analysis_agent import analyze_results

router = APIRouter()

@router.post("/chat/stream")
def chat_stream(req: ChatRequest):

    def event_stream():
        yield json.dumps({"stage": "thinking"}) + "\n"
        time.sleep(0.5)

        decision, tool_results = run_agentic_flow(
            query=req.query,
            serpapi_key=req.serpapi_key,
            groq_api_key=req.groq_api_key
        )

        yield json.dumps({-
            "stage": "tools_selected",
            "tools": decision["tools"]
        }) + "\n"

        for tool in tool_results:
            yield json.dumps({
                "stage": "tool_result",
                "tool": tool["type"],
                "count": len(tool["results"])
            }) + "\n"

        analysis = analyze_results(
            decision, tool_results, req.groq_api_key
        )

        for chunk in analysis.split("\n"):
            yield json.dumps({
                "stage": "analysis",
                "text": chunk
            }) + "\n"
            time.sleep(0.05)

        yield json.dumps({"stage": "done"}) + "\n"

    return StreamingResponse(event_stream(), media_type="application/json")
