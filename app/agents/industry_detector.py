from app.llm.llm_client import run_llm
import json


def detect_industry(company, tool_results, company_text):

    # collect evidence text
    evidence = ""

    for key, val in tool_results.items():
        evidence += f"\n{key.upper()}:\n{str(val)[:1500]}"

    evidence += f"\nCOMPANY TEXT:\n{company_text[:1500]}"

    prompt = f"""
You are a senior market analyst.

From company info below, detect industry.

Choose ONE:

saas
manufacturing
finance
healthcare
retail
it_services
education
unknown

Return ONLY JSON:
{{ "industry": "..." }}

Company: {company}

Data:
{evidence}
"""

    resp = run_llm(prompt)

    try:
        return json.loads(resp)["industry"].lower()
    except:
        return "unknown"