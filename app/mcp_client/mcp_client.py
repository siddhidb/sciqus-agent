import requests

MCP_SERVER_URL = "http://localhost:9000/tools/call"

def call_mcp_tool(tool_name: str, company: str, serpapi_key: str):
    payload = {
        "tool": tool_name,
        "company": company,
        "serpapi_key": serpapi_key
    }

    response = requests.post(MCP_SERVER_URL, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()
