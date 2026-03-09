import json
import subprocess
import sys

proc = subprocess.Popen(
    [sys.executable, "-m", "app.mcp_server.server"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
)

# 1️⃣ Initialize
proc.stdin.write(json.dumps({
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "clientInfo": {"name": "client", "version": "1.0"},
        "capabilities": {}
    }
}) + "\n")

# 2️⃣ Call Glassdoor tool
proc.stdin.write(json.dumps({
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/call",
    "params": {
        "name": "glassdoor",
        "arguments": {
            "company": "Sciqus Infotech"
        }
    }
}) + "\n")

proc.stdin.flush()

# Read responses
for _ in range(6):
    print(proc.stdout.readline())
