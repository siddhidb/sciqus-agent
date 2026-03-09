

import uuid
import os
from dotenv import load_dotenv

load_dotenv(override=True)
from app.agentic.run_agentic_flow import run_agentic_flow
from app.agents.unified_agent import unified_agent

load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_KEY")
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

print("SERPAPI KEY =", SERPAPI_KEY)
print("GEMINI KEY =", GEMINI_KEY)

query = input("Enter query: ")
run_id = str(uuid.uuid4())

print("\n🚀 RUNNING UNIFIED AGENT\n")

decision = unified_agent(query, GEMINI_KEY, run_id)
print("\n✅ DECISION:", decision)

print("\n🚀 RUNNING FULL PIPELINE\n")

result = run_agentic_flow(
    query=query,
    serpapi_key=SERPAPI_KEY,
    gemini_api_key=GEMINI_KEY,
    run_id=run_id
)

print("\n==============================")
print("📦 RAW TOOL DATA")
print(result["sources"])

print("\n==============================")
print("📊 EXTRACTED EVIDENCE")
print(result["evidence"])

print("\n==============================")
print("🧠 EXTERNAL SIGNALS")
print(result["external_signals"])

print("\n==============================")
print("📈 NORMALIZED SIGNALS")
print(result["normalized_signals"])