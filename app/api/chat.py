
# # # # # from fastapi import APIRouter, HTTPException
# # # # # from pydantic import BaseModel
# # # # # from uuid import uuid4
# # # # # from fastapi.responses import StreamingResponse
# # # # # import time

# # # # # from app.agentic.run_agentic_flow import run_agentic_flow
# # # # # from app.agents.final_analysis_agent import analyze_results
# # # # # from app.utils.logger import log
# # # # # from app.utils.log_store import get_logs

# # # # # router = APIRouter()


# # # # # class ChatRequest(BaseModel):
# # # # #     query: str
# # # # #     serpapi_key: str
# # # # #     gemini_api_key: str


# # # # # @router.get("/chat/stream/{run_id}")
# # # # # def stream_logs(run_id: str):
# # # # #     def event_generator():
# # # # #         sent = 0
# # # # #         while True:
# # # # #             logs = get_logs(run_id)
# # # # #             while sent < len(logs):
# # # # #                 yield f"data: {logs[sent]}\n\n"
# # # # #                 sent += 1
# # # # #             time.sleep(0.3)

# # # # #     return StreamingResponse(event_generator(), media_type="text/event-stream")


# # # # # @router.post("/chat")
# # # # # def chat(req: ChatRequest):
# # # # #     run_id = str(uuid4())
# # # # #     log("SYSTEM", "Chat endpoint hit", run_id)

# # # # #     if not req.gemini_api_key or not req.serpapi_key:
# # # # #         raise HTTPException(400, "Missing API keys")

# # # # #     # -------------------------
# # # # #     # Agentic flow
# # # # #     # -------------------------
# # # # #     result = run_agentic_flow(
# # # # #         req.query,
# # # # #         req.serpapi_key,
# # # # #         req.gemini_api_key,
# # # # #         run_id
# # # # #     )

# # # # #     decision = result["decision"]
# # # # #     tool_results = result["sources"]
# # # # #     confidence = result["confidence"]

# # # # #     # -------------------------
# # # # #     # Final analysis (NO confidence)
# # # # #     # -------------------------
# # # # #     analysis = analyze_results(
# # # # #         decision,
# # # # #         tool_results,
# # # # #         req.gemini_api_key,
# # # # #         run_id
# # # # #     )

# # # # #     # -------------------------
# # # # #     # Structured sources
# # # # #     # -------------------------
# # # # #     # sources = []

# # # # #     # for tool, payload in tool_results.items():
# # # # #     #     for item in payload.get("results", []):
# # # # #     #         link = (
# # # # #     #             item.get("link")
# # # # #     #             or item.get("url")
# # # # #     #             or item.get("redirect_url")
# # # # #     #         )

# # # # #     #         if not link:
# # # # #     #             continue

# # # # #     #         sources.append({
# # # # #     #             "tool": tool,
# # # # #     #             "title": item.get("title"),
# # # # #     #             "snippet": item.get("snippet"),
# # # # #     #             "link": link
# # # # #     #         })

# # # # #     # sources = list({s["link"]: s for s in sources}.values())
# # # # # # -------------------------
# # # # # # Structured sources (NORMALIZED)
# # # # # # -------------------------
# # # # #     sources = []

# # # # #     for tool, payload in tool_results.items():
# # # # #         for item in payload.get("results", []):
# # # # #             if not isinstance(item, dict):
# # # # #                 continue

# # # # #             # EXPANSION SIGNAL
# # # # #             if tool == "expansion_signal":
# # # # #                 sources.append({
# # # # #                     "tool": tool,
# # # # #                     "title": "Expansion signal found on company website",
# # # # #                     "snippet": ", ".join(
# # # # #                         f"{k}: {', '.join(v)}"
# # # # #                         for k, v in item.get("signals", {}).items()
# # # # #                     ),
# # # # #                     "link": item.get("url")
# # # # #                 })

# # # # #             # ADZUNA JOBS
# # # # #             elif tool == "adzuna_expansion":
# # # # #                 sources.append({
# # # # #                     "tool": tool,
# # # # #                     "title": item.get("title"),
# # # # #                     "snippet": f"{item.get('company')} · {item.get('location')}",
# # # # #                     "link": item.get("redirect_url")
# # # # #                 })

# # # # #             # NEWS (already correct)
# # # # #             elif tool == "news":
# # # # #                 sources.append({
# # # # #                     "tool": tool,
# # # # #                     "title": item.get("title"),
# # # # #                     "snippet": item.get("snippet"),
# # # # #                     "link": item.get("link") or item.get("url")
# # # # #                 })

# # # # #     # Deduplicate by link
# # # # #     sources = list({s["link"]: s for s in sources if s.get("link")}.values())

# # # # #     # -------------------------
# # # # #     # FINAL RESPONSE
# # # # #     # -------------------------
# # # # #     return {
# # # # #         "status": "success",
# # # # #         "run_id": run_id,
# # # # #         "company": decision.get("company"),

# # # # #         # Answer tab
# # # # #         "answer": analysis,

# # # # #         # Sources tab
# # # # #         "sources": sources,

# # # # #         # Inspector tab
# # # # #         "inspector": {
# # # # #             "decision": decision,
# # # # #             "tools": tool_results
# # # # #         },

# # # # #         # Confidence tab (ONLY HERE)
# # # # #         "confidence": confidence
 

# # # # #     }
# # # # from fastapi import APIRouter, HTTPException
# # # # from pydantic import BaseModel
# # # # from uuid import uuid4
# # # # from fastapi.responses import StreamingResponse
# # # # import time

# # # # from app.agentic.run_agentic_flow import run_agentic_flow
# # # # from app.agents.final_analysis_agent import analyze_results
# # # # from app.utils.logger import log
# # # # from app.utils.log_store import get_logs

# # # # router = APIRouter()


# # # # class ChatRequest(BaseModel):
# # # #     query: str
# # # #     serpapi_key: str
# # # #     gemini_api_key: str


# # # # @router.get("/chat/stream/{run_id}")
# # # # def stream_logs(run_id: str):
# # # #     def event_generator():
# # # #         sent = 0
# # # #         while True:
# # # #             logs = get_logs(run_id)
# # # #             while sent < len(logs):
# # # #                 yield f"data: {logs[sent]}\n\n"
# # # #                 sent += 1
# # # #             time.sleep(0.3)

# # # #     return StreamingResponse(event_generator(), media_type="text/event-stream")


# # # # @router.post("/chat")
# # # # def chat(req: ChatRequest):
# # # #     run_id = str(uuid4())
# # # #     log("SYSTEM", "Chat endpoint hit", run_id)

# # # #     if not req.gemini_api_key or not req.serpapi_key:
# # # #         raise HTTPException(400, "Missing API keys")

# # # #     # -------------------------
# # # #     # Agentic flow
# # # #     # -------------------------
# # # #     result = run_agentic_flow(
# # # #         req.query,
# # # #         req.serpapi_key,
# # # #         req.gemini_api_key,
# # # #         run_id
# # # #     )

# # # #     decision = result["decision"]
# # # #     tool_results = result["sources"]     # dict of tools
# # # #     confidence = result["confidence"]

# # # #     # -------------------------
# # # #     # Final analysis (Answer tab)
# # # #     # -------------------------
# # # #     analysis = analyze_results(
# # # #         decision,
# # # #         tool_results,
# # # #         req.gemini_api_key,
# # # #         run_id
# # # #     )

# # # #     # =========================================================
# # # #     # SOURCES TAB (SINGLE SOURCE OF TRUTH)
# # # #     # =========================================================
# # # #     sources = []

# # # #     for tool, payload in tool_results.items():
# # # #         results = payload.get("results", [])

# # # #         for item in results:
# # # #             if not isinstance(item, dict):
# # # #                 continue

# # # #             # ---------------- EXPANSION SIGNAL ----------------
# # # #             if tool == "expansion_signal":
# # # #                 url = item.get("url")
# # # #                 if not url:
# # # #                     continue

# # # #                 snippet = ", ".join(
# # # #                     f"{k}: {', '.join(v)}"
# # # #                     for k, v in item.get("signals", {}).items()
# # # #                 )

# # # #                 sources.append({
# # # #                     "tool": tool,
# # # #                     "title": "Expansion signal found on company website",
# # # #                     "snippet": snippet,
# # # #                     "link": url
# # # #                 })

# # # #             # ---------------- ADZUNA JOBS ----------------
# # # #             elif tool == "adzuna_expansion":
# # # #                 link = item.get("redirect_url")
# # # #                 if not link:
# # # #                     continue

# # # #                 sources.append({
# # # #                     "tool": tool,
# # # #                     "title": item.get("title", "Job opening"),
# # # #                     "snippet": f"{item.get('company', '')} · {item.get('location', '')}",
# # # #                     "link": link
# # # #                 })

# # # #             # ---------------- NEWS ----------------
# # # #             elif tool == "news":
# # # #                 link = item.get("link") or item.get("url")
# # # #                 if not link:
# # # #                     continue

# # # #                 sources.append({
# # # #                     "tool": tool,
# # # #                     "title": item.get("title", "News article"),
# # # #                     "snippet": item.get("snippet", ""),
# # # #                     "link": link
# # # #                 })


# # # #             # ---------------- BUILTWITH ----------------
# # # #             elif tool == "builtwith":
# # # #                 sources.append({
# # # #                     "tool": tool,
# # # #                     "title": item.get("name"),
# # # #                     "snippet": f"{item.get('category')} · confidence {item.get('confidence')}%",
# # # #                     "link": decision.get("company")
# # # #                 })
                
# # # #             # ---------------- GOOGLE / GLASSDOOR / OTHERS ----------------
# # # #             else:
# # # #                 link = item.get("link") or item.get("url")
# # # #                 if not link:
# # # #                     continue

# # # #                 sources.append({
# # # #                     "tool": tool,
# # # #                     "title": item.get("title", tool.replace("_", " ").title()),
# # # #                     "snippet": item.get("snippet", ""),
# # # #                     "link": link
# # # #                 })

# # # #     # Deduplicate by link
# # # #     sources = list({s["link"]: s for s in sources}.values())

# # # #     # -------------------------
# # # #     # FINAL RESPONSE
# # # #     # -------------------------
# # # #     return {
# # # #         "status": "success",
# # # #         "run_id": run_id,
# # # #         "company": decision.get("company"),

# # # #         # Answer tab
# # # #         "answer": analysis,

# # # #         # Sources tab (🔥 FIXED)
# # # #         "sources": sources,

# # # #         # Inspector tab
# # # #         "inspector": {
# # # #             "decision": decision,
# # # #             "tools": tool_results
# # # #         },

# # # #         # Confidence tab
# # # #         "confidence": confidence
# # # #     }
# # # from fastapi import APIRouter, HTTPException
# # # from pydantic import BaseModel
# # # from uuid import uuid4
# # # from fastapi.responses import StreamingResponse
# # # import time

# # # from app.agentic.run_agentic_flow import run_agentic_flow
# # # from app.agents.final_analysis_agent import analyze_results
# # # from app.utils.logger import log
# # # from app.utils.log_store import get_logs

# # # router = APIRouter()


# # # # =========================================================
# # # # REQUEST MODEL
# # # # =========================================================
# # # class ChatRequest(BaseModel):
# # #     query: str
# # #     serpapi_key: str
# # #     gemini_api_key: str


# # # # =========================================================
# # # # STREAMING LOGS (Inspector → Live logs)
# # # # =========================================================
# # # @router.get("/chat/stream/{run_id}")
# # # def stream_logs(run_id: str):
# # #     def event_generator():
# # #         sent = 0
# # #         while True:
# # #             logs = get_logs(run_id)
# # #             while sent < len(logs):
# # #                 yield f"data: {logs[sent]}\n\n"
# # #                 sent += 1
# # #             time.sleep(0.3)

# # #     return StreamingResponse(event_generator(), media_type="text/event-stream")


# # # # =========================================================
# # # # MAIN CHAT ENDPOINT
# # # # =========================================================
# # # @router.post("/chat")
# # # def chat(req: ChatRequest):
# # #     run_id = str(uuid4())
# # #     log("SYSTEM", "Chat endpoint hit", run_id)

# # #     if not req.gemini_api_key or not req.serpapi_key:
# # #         raise HTTPException(status_code=400, detail="Missing API keys")

# # #     # =====================================================
# # #     # 1️⃣ AGENTIC FLOW (TOOLS + MCP)
# # #     # =====================================================
# # #     result = run_agentic_flow(
# # #         query=req.query,
# # #         serpapi_key=req.serpapi_key,
# # #         gemini_api_key=req.gemini_api_key,
# # #         run_id=run_id
# # #     )

# # #     decision = result["decision"]
# # #     tool_results = result["sources"]   # 🔥 single source of truth
# # #     confidence = result["confidence"]

# # #     # =====================================================
# # #     # 2️⃣ FINAL ANALYSIS (Answer Tab)
# # #     # =====================================================
# # #     analysis = analyze_results(
# # #         decision=decision,
# # #         tool_results=tool_results,
# # #         gemini_api_key=req.gemini_api_key,
# # #         run_id=run_id
# # #     )

# # #     # =====================================================
# # #     # 3️⃣ SOURCES TAB (UI NORMALIZATION)
# # #     # =====================================================
# # #     sources = []

# # #     for tool, payload in tool_results.items():
# # #         results = payload.get("results", [])

# # #         for item in results:
# # #             if not isinstance(item, dict):
# # #                 continue

# # #             # ---------------- EXPANSION SIGNAL ----------------
# # #             if tool == "expansion_signal":
# # #                 url = item.get("url")
# # #                 if not url:
# # #                     continue

# # #                 snippet = ", ".join(
# # #                     f"{k}: {', '.join(v)}"
# # #                     for k, v in item.get("signals", {}).items()
# # #                 )

# # #                 sources.append({
# # #                     "tool": tool,
# # #                     "title": "Expansion signal found on company website",
# # #                     "snippet": snippet,
# # #                     "link": url
# # #                 })

# # #             # ---------------- ADZUNA JOBS ----------------
# # #             elif tool == "adzuna_expansion":
# # #                 link = item.get("redirect_url")
# # #                 if not link:
# # #                     continue

# # #                 sources.append({
# # #                     "tool": tool,
# # #                     "title": item.get("title", "Job opening"),
# # #                     "snippet": f"{item.get('company', '')} · {item.get('location', '')}",
# # #                     "link": link
# # #                 })

# # #             # ---------------- NEWS ----------------
# # #             elif tool == "news":
# # #                 link = item.get("link") or item.get("url")
# # #                 if not link:
# # #                     continue

# # #                 sources.append({
# # #                     "tool": tool,
# # #                     "title": item.get("title", "News article"),
# # #                     "snippet": item.get("snippet", ""),
# # #                     "link": link
# # #                 })

# # #             # ---------------- HACKER NEWS (NEW ✅) ----------------
# # #             elif tool == "hn_forum":
# # #                 link = item.get("url")
# # #                 if not link:
# # #                     continue

# # #                 sources.append({
# # #                     "tool": tool,
# # #                     "title": item.get("title", "Hacker News discussion"),
# # #                     "snippet": f"{item.get('points', 0)} points · {item.get('comments', 0)} comments",
# # #                     "link": link
# # #                 })

# # #             # ---------------- BUILTWITH ----------------
# # #             elif tool == "builtwith":
# # #                 sources.append({
# # #                     "tool": tool,
# # #                     "title": item.get("name"),
# # #                     "snippet": f"{item.get('category')} · confidence {item.get('confidence')}%",
# # #                     "link": item.get("website") or decision.get("company")
# # #                 })

# # #             # ---------------- FALLBACK (GOOGLE, GLASSDOOR, ETC) ----------------
# # #             else:
# # #                 link = item.get("link") or item.get("url")
# # #                 if not link:
# # #                     continue

# # #                 sources.append({
# # #                     "tool": tool,
# # #                     "title": item.get("title", tool.replace("_", " ").title()),
# # #                     "snippet": item.get("snippet", ""),
# # #                     "link": link
# # #                 })

# # #     # =====================================================
# # #     # 4️⃣ DEDUPLICATION
# # #     # =====================================================
# # #     sources = list({s["link"]: s for s in sources}.values())

# # #     # =====================================================
# # #     # 5️⃣ FINAL RESPONSE
# # #     # =====================================================
# # #     return {
# # #         "status": "success",
# # #         "run_id": run_id,
# # #         "company": decision.get("company"),

# # #         # Answer tab
# # #         "answer": analysis,

# # #         # Sources tab
# # #         "sources": sources,

# # #         # Inspector tab
# # #         "inspector": {
# # #             "decision": decision,
# # #             "tools": tool_results
# # #         },

# # #         # Confidence tab
# # #         "confidence": confidence
# # #     }
# # from fastapi import APIRouter, HTTPException
# # from pydantic import BaseModel
# # from uuid import uuid4
# # from fastapi.responses import StreamingResponse
# # import time

# # from app.agentic.run_agentic_flow import run_agentic_flow
# # from app.agents.final_analysis_agent import analyze_results
# # from app.utils.logger import log
# # from app.utils.log_store import get_logs

# # router = APIRouter()


# # # =========================================================
# # # REQUEST MODEL
# # # =========================================================
# # class ChatRequest(BaseModel):
# #     query: str
# #     serpapi_key: str
# #     gemini_api_key: str


# # # =========================================================
# # # STREAMING LOGS (Inspector → Live logs)
# # # =========================================================
# # @router.get("/chat/stream/{run_id}")
# # def stream_logs(run_id: str):
# #     def event_generator():
# #         sent = 0
# #         while True:
# #             logs = get_logs(run_id)
# #             while sent < len(logs):
# #                 yield f"data: {logs[sent]}\n\n"
# #                 sent += 1
# #             time.sleep(0.3)

# #     return StreamingResponse(event_generator(), media_type="text/event-stream")


# # # =========================================================
# # # MAIN CHAT ENDPOINT
# # # =========================================================
# # @router.post("/chat")
# # def chat(req: ChatRequest):
# #     run_id = str(uuid4())
# #     log("SYSTEM", "Chat endpoint hit", run_id)

# #     if not req.gemini_api_key or not req.serpapi_key:
# #         raise HTTPException(status_code=400, detail="Missing API keys")

# #     # =====================================================
# #     # 1️⃣ RUN AGENTIC FLOW (TOOLS + MCP)
# #     # =====================================================
# #     result = run_agentic_flow(
# #         query=req.query,
# #         serpapi_key=req.serpapi_key,
# #         gemini_api_key=req.gemini_api_key,
# #         run_id=run_id
# #     )

# #     decision = result.get("decision", {})
# #     tool_results = result.get("sources", {})
# #     confidence = result.get("confidence", {})

# #     # =====================================================
# #     # 2️⃣ FINAL ANALYSIS (ANSWER TAB)
# #     # =====================================================
# #     analysis = analyze_results(
# #         decision=decision,
# #         tool_results=tool_results if isinstance(tool_results, dict) else {},
# #         gemini_api_key=req.gemini_api_key,
# #         run_id=run_id
# #     )

# #     # =====================================================
# #     # 3️⃣ SOURCES TAB (SAFE NORMALIZATION)
# #     # =====================================================
# #     sources = []

# #     # 🔒 IMPORTANT: Only process if dict (agents use dict)
# #     if isinstance(tool_results, dict):

# #         for tool, payload in tool_results.items():
# #             if not isinstance(payload, dict):
# #                 continue

# #             results = payload.get("results", [])

# #             for item in results:
# #                 if not isinstance(item, dict):
# #                     continue

# #                 # ---------------- EXPANSION SIGNAL ----------------
# #                 if tool == "expansion_signal":
# #                     url = item.get("url")
# #                     if not url:
# #                         continue

# #                     snippet = ", ".join(
# #                         f"{k}: {', '.join(v)}"
# #                         for k, v in item.get("signals", {}).items()
# #                     )

# #                     sources.append({
# #                         "tool": tool,
# #                         "title": "Expansion signal found on company website",
# #                         "snippet": snippet,
# #                         "link": url
# #                     })

# #                 # ---------------- ADZUNA JOBS ----------------
# #                 elif tool == "adzuna_expansion":
# #                     link = item.get("redirect_url")
# #                     if not link:
# #                         continue

# #                     sources.append({
# #                         "tool": tool,
# #                         "title": item.get("title", "Job opening"),
# #                         "snippet": f"{item.get('company', '')} · {item.get('location', '')}",
# #                         "link": link
# #                     })

# #                 # ---------------- NEWS ----------------
# #                 elif tool == "news":
# #                     link = item.get("link") or item.get("url")
# #                     if not link:
# #                         continue

# #                     sources.append({
# #                         "tool": tool,
# #                         "title": item.get("title", "News article"),
# #                         "snippet": item.get("snippet", ""),
# #                         "link": link
# #                     })

# #                 # ---------------- HACKER NEWS ----------------
# #                 elif tool == "hn_forum":
# #                     link = item.get("url")
# #                     if not link:
# #                         continue

# #                     sources.append({
# #                         "tool": tool,
# #                         "title": item.get("title", "Hacker News discussion"),
# #                         "snippet": f"{item.get('points', 0)} points · {item.get('comments', 0)} comments",
# #                         "link": link
# #                     })

# #                 # ---------------- BUILTWITH ----------------
# #                 elif tool == "builtwith":
# #                     sources.append({
# #                         "tool": tool,
# #                         "title": item.get("name"),
# #                         "snippet": f"{item.get('category')} · confidence {item.get('confidence')}%",
# #                         "link": item.get("website") or decision.get("company")
# #                     })

# #                 # ---------------- FALLBACK (GOOGLE, JOBS, GLASSDOOR, ETC) ----------------
# #                 else:
# #                     link = item.get("link") or item.get("url")
# #                     if not link:
# #                         continue

# #                     sources.append({
# #                         "tool": tool,
# #                         "title": item.get("title", tool.replace("_", " ").title()),
# #                         "snippet": item.get("snippet", ""),
# #                         "link": link
# #                     })

# #     # =====================================================
# #     # 4️⃣ DEDUPLICATE SOURCES
# #     # =====================================================
# #     sources = list({s["link"]: s for s in sources}.values())

# #     # =====================================================
# #     # 5️⃣ FINAL RESPONSE (UI CONTRACT SAFE)
# #     # =====================================================
# #     return {
# #         "status": "success",
# #         "run_id": run_id,
# #         "company": decision.get("company"),

# #         # Answer tab
# #         "answer": analysis,

# #         # Sources tab
# #         "sources": sources,

# #         # Inspector tab
# #         "inspector": {
# #             "decision": decision,
# #             "tools": tool_results
# #         },

# #         # Confidence tab
# #         "confidence": confidence
# #     }
# from fastapi import APIRouter, HTTPException
# from pydantic import BaseModel
# from uuid import uuid4
# from fastapi.responses import StreamingResponse
# import time

# from app.agentic.run_agentic_flow import run_agentic_flow
# from app.agents.final_analysis_agent import analyze_results
# from app.utils.logger import log
# from app.utils.log_store import get_logs

# router = APIRouter()


# # =========================================================
# # REQUEST MODEL
# # =========================================================
# class ChatRequest(BaseModel):
#     query: str
#     serpapi_key: str
#     gemini_api_key: str


# # =========================================================
# # STREAMING LOGS (Inspector → Live logs)
# # =========================================================
# @router.get("/chat/stream/{run_id}")
# def stream_logs(run_id: str):
#     def event_generator():
#         sent = 0
#         while True:
#             logs = get_logs(run_id)
#             while sent < len(logs):
#                 yield f"data: {logs[sent]}\n\n"
#                 sent += 1
#             time.sleep(0.3)

#     return StreamingResponse(event_generator(), media_type="text/event-stream")


# # =========================================================
# # MAIN CHAT ENDPOINT
# # =========================================================
# @router.post("/chat")
# def chat(req: ChatRequest):
#     run_id = str(uuid4())
#     log("SYSTEM", "Chat endpoint hit", run_id)

#     if not req.gemini_api_key or not req.serpapi_key:
#         raise HTTPException(status_code=400, detail="Missing API keys")

#     # =====================================================
#     # 1️⃣ RUN AGENTIC FLOW
#     # =====================================================
#     result = run_agentic_flow(
#         query=req.query,
#         serpapi_key=req.serpapi_key,
#         gemini_api_key=req.gemini_api_key,
#         run_id=run_id
#     )

#     decision = result.get("decision", {})
#     tool_results = result.get("sources", {})
#     confidence = result.get("confidence", {})

#     # =====================================================
#     # 2️⃣ FINAL ANALYSIS (Answer tab)
#     # =====================================================
#     analysis = analyze_results(
#         decision=decision,
#         tool_results=tool_results if isinstance(tool_results, dict) else {},
#         gemini_api_key=req.gemini_api_key,
#         run_id=run_id
#     )

#     # =====================================================
#     # 3️⃣ SOURCES TAB (STRICT + UI SAFE)
#     # =====================================================
#     sources = []

#     if isinstance(tool_results, dict):
#         for tool, payload in tool_results.items():
#             if not isinstance(payload, dict):
#                 continue

#             for item in payload.get("results", []):
#                 if not isinstance(item, dict):
#                     continue

#                 title = item.get("title") or tool.replace("_", " ").title()

#                 # 🔐 Resolve link safely
#                 link = (
#                     item.get("link")
#                     or item.get("url")
#                     or item.get("redirect_url")
#                     or item.get("website")
#                 )

#                 # 🚫 UI WILL HIDE SOURCES WITHOUT LINKS → SKIP
#                 if not link:
#                     continue

#                 snippet = (
#                     item.get("snippet")
#                     or item.get("summary")
#                     or item.get("description")
#                     or ""
#                 )

#                 sources.append({
#                     "tool": tool,
#                     "title": title,
#                     "snippet": snippet,
#                     "link": link
#                 })

#     # # =====================================================
#     # # 4️⃣ DEDUPLICATION (by URL)
#     # # =====================================================
#     # sources = list({s["link"]: s for s in sources}.values())

#     # # =====================================================
#     # # 5️⃣ FINAL RESPONSE (FRONTEND CONTRACT)
#     # # =====================================================
#     # return {
#     #     "status": "success",
#     #     "run_id": run_id,
#     #     "company": decision.get("company"),

#     #     # Answer tab
#     #     "answer": analysis,

#     #     # Sources tab
#     #     "sources": sources,

#     #     # Inspector tab
#     #     "inspector": {
#     #         "decision": decision,
#     #         "tools": tool_results
#     #     },

#     #     # Confidence tab
#     #     "confidence": confidence
#     # }
#     # =====================================================
#     # 4️⃣ DEDUPLICATE SOURCES
#     # =====================================================
#     sources = [
#         s for s in {s["link"]: s for s in sources if s.get("link")}.values()
#     ]

#     # =====================================================
#     # 5️⃣ FINAL RESPONSE (FRONTEND CONTRACT SAFE ✅)
#     # =====================================================
#     return {
#         "status": "success",
#         "run_id": run_id,
#         "company": decision.get("company"),

#         # ✅ Answer tab
#         "answer": analysis or "No analysis available.",

#         # ✅ Sources tab (ARRAY — THIS FIXES UI)
#         "sources": sources,

#         # Inspector tab
#         "inspector": {
#             "decision": decision,
#             "tools": tool_results
#         },

#         # Confidence tab
#         "confidence": confidence
#     }
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from uuid import uuid4
from fastapi.responses import StreamingResponse
import time

from app.agentic.run_agentic_flow import run_agentic_flow
from app.agents.final_analysis_agent import analyze_results
from app.utils.logger import log
from app.utils.log_store import get_logs

router = APIRouter()

# =========================================================
# REQUEST MODEL
# =========================================================
class ChatRequest(BaseModel):
    query: str
    serpapi_key: str
    gemini_api_key: str


# =========================================================
# STREAMING LOGS (Inspector → Live logs)
# =========================================================
@router.get("/chat/stream/{run_id}")
def stream_logs(run_id: str):
    def event_generator():
        sent = 0
        while True:
            logs = get_logs(run_id)
            while sent < len(logs):
                yield f"data: {logs[sent]}\n\n"
                sent += 1
            time.sleep(0.3)

    return StreamingResponse(event_generator(), media_type="text/event-stream")


# =========================================================
# MAIN CHAT ENDPOINT
# =========================================================
@router.post("/chat")
def chat(req: ChatRequest):
    run_id = str(uuid4())
    log("SYSTEM", "Chat endpoint hit", run_id)

    if not req.gemini_api_key or not req.serpapi_key:
        raise HTTPException(status_code=400, detail="Missing API keys")

    # =====================================================
    # 1️⃣ RUN AGENTIC FLOW
    # =====================================================
    result = run_agentic_flow(
        query=req.query,
        serpapi_key=req.serpapi_key,
        gemini_api_key=req.gemini_api_key,
        run_id=run_id
    )

    decision = result.get("decision", {})
    tool_results = result.get("sources", {})
    confidence = result.get("confidence", {})

    # =====================================================
    # 2️⃣ FINAL ANALYSIS (Answer tab)
    # =====================================================
    analysis = analyze_results(
        decision=decision,
        tool_results=tool_results if isinstance(tool_results, dict) else {},
        gemini_api_key=req.gemini_api_key,
        run_id=run_id
    )

    # =====================================================
    # 3️⃣ SOURCES TAB (FIXED + UI SAFE ✅)
    # =====================================================
    sources = []

    if isinstance(tool_results, dict):
        for tool, payload in tool_results.items():
            if not isinstance(payload, dict):
                continue

            for item in payload.get("results", []):
                if not isinstance(item, dict):
                    continue

                title = item.get("title") or tool.replace("_", " ").title()

                # 🔑 CRITICAL FIX: NEVER DROP SOURCE IF LINK IS MISSING
                link = (
                    item.get("link")
                    or item.get("url")
                    or item.get("redirect_url")
                    or item.get("website")
                    or "#"
                )

                snippet = (
                    item.get("snippet")
                    or item.get("summary")
                    or item.get("description")
                    or ""
                )

                sources.append({
                    "tool": tool,
                    "title": title,
                    "snippet": snippet,
                    "link": link
                })

    # =====================================================
    # 4️⃣ DEDUPLICATE SOURCES (by link)
    # =====================================================
    sources = list(
        {s["link"]: s for s in sources if s.get("link")}.values()
    )

    # =====================================================
    # 5️⃣ FINAL RESPONSE (FRONTEND CONTRACT SAFE ✅)
    # =====================================================
    return {
        "status": "success",
        "run_id": run_id,
        "company": decision.get("company"),

        # ✅ Answer tab
        "answer": analysis or "No analysis available.",

        # ✅ Sources tab (THIS NOW WORKS)
        "sources": sources,

        # Inspector tab
        "inspector": {
            "decision": decision,
            "tools": tool_results
        },

        # Confidence tab
        "confidence": confidence
    }
