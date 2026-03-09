from app.tools.adzuna_jobs_tool import adzuna_jobs_tool
import json

result = adzuna_jobs_tool("Infosys")
print(json.dumps(result, indent=2))
