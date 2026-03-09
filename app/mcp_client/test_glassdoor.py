import json
import subprocess
import sys

proc = subprocess.Popen(
    [sys.executable, "-m", "app.mcp_server.server"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
)

# Initialize MCP
init_msg = {
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2024-11-05",
        "clientInfo": {
            "name": "test-client",
            "version": "0.1"
        },
        "capabilities": {}
    }
}

proc.stdin.write(json.dumps(init_msg) + "\n")
proc.stdin.flush()

# List tools
tools_msg = {
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
}

proc.stdin.write(json.dumps(tools_msg) + "\n")
proc.stdin.flush()

# Read responses
for _ in range(4):
    print(proc.stdout.readline())
