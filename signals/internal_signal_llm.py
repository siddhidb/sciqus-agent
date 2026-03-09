import json
import re
from app.llm.llm_client import run_llm_json
from app.utils.logger import log


# ==========================================================
# DEFAULT INTERNAL SIGNAL TEMPLATE
# ==========================================================
DEFAULT_SIGNALS = {
    "product_usage": "UNKNOWN",
    "engagement_level": "UNKNOWN",
    "renewal_risk": "UNKNOWN",
    "competitor_presence": "UNKNOWN",
    "upsell_potential": "UNKNOWN",
    "support_sentiment": "UNKNOWN",
    "account_health": "UNKNOWN"
}


# ==========================================================
# SAFE JSON PARSER
# ==========================================================
def safe_json(data):

    if isinstance(data, dict):
        return data

    if isinstance(data, list):
        return data[0] if data else DEFAULT_SIGNALS.copy()

    try:
        parsed = json.loads(data)
        if isinstance(parsed, list):
            return parsed[0]
        return parsed
    except:
        pass

    match = re.search(r"\{.*\}", str(data), re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except:
            pass

    return DEFAULT_SIGNALS.copy()

# ==========================================================
# MAIN INTERNAL SIGNAL EXTRACTION
# ==========================================================
def extract_internal_signals_llm(
    company: str,
    crm_data: dict | list | str,
    run_id: str | None = None,
):
    """
    Convert raw internal data → structured internal signals.

    Works with:
    - CRM history
    - Product usage logs
    - Support tickets
    - Emails & meetings
    - Campaign engagement
    - Competitor info

    Returns structured signals for white-space scoring.
    """

    if run_id:
        log("SIGNALS", f"[Internal] Extracting signals for {company}", run_id)

    prompt = f"""
You are a senior Customer Success Intelligence Analyst.

Company: {company}

You are given internal company account data.

Analyze carefully and extract structured customer signals.

Return ONLY JSON.

Signals to extract:

1. product_usage → HIGH | MEDIUM | LOW | UNKNOWN
2. engagement_level → HIGH | MEDIUM | LOW | UNKNOWN
3. renewal_risk → HIGH | MEDIUM | LOW | UNKNOWN
4. competitor_presence → HIGH | MEDIUM | LOW | UNKNOWN
5. upsell_potential → HIGH | MEDIUM | LOW | UNKNOWN
6. support_sentiment → POSITIVE | NEGATIVE | NEUTRAL | UNKNOWN
7. account_health → GOOD | AVERAGE | RISKY | UNKNOWN

Guidelines:

• High product usage → frequent logins, high feature usage
• Low engagement → few meetings, no email replies
• Renewal risk → low usage + negative support tickets
• Competitor presence → mentions of other vendors
• Upsell potential → high growth + unmet needs
• Support sentiment → tone of support tickets
• Account health → combine all signals

Internal Data:
{crm_data}
"""

    try:
        signals = run_llm_json(prompt, task="signals")
        signals = safe_json(signals)

        # fill missing keys
        for k in DEFAULT_SIGNALS:
            signals.setdefault(k, "UNKNOWN")

        if run_id:
            log("SIGNALS", f"[Internal] Extracted signals: {signals}", run_id)

        return signals

    except Exception as e:
        if run_id:
            log("ERROR", f"[Internal Signals] Failed: {e}", run_id)
        return DEFAULT_SIGNALS.copy()


# ==========================================================
# DUMMY DATA GENERATOR (FOR TESTING)
# ==========================================================
def generate_dummy_internal_data(company: str):
    """
    Use this until CRM integration is ready.
    """

    return {
        "crm_history": [
            "Purchased Core Analytics module in 2023",
            "No upgrade since then",
            "Renewal due in 4 months"
        ],
        "product_usage": [
            "Low login activity last 60 days",
            "Feature adoption below industry average"
        ],
        "support_tickets": [
            "Complaint about slow automation workflows",
            "Requested new AI features"
        ],
        "meetings": [
            "Missed last quarterly review",
            "No response to email campaign"
        ],
        "competitor_mentions": [
            "Evaluating Salesforce Einstein",
            "Looking at Microsoft Copilot"
        ]
    }


# ==========================================================
# QUICK TEST
# ==========================================================
if __name__ == "__main__":
    dummy = generate_dummy_internal_data("Infosys")

    signals = extract_internal_signals_llm(
        company="Infosys",
        crm_data=dummy,
        run_id="TEST_RUN"
    )

    print("\nInternal Signals:")
    print(json.dumps(signals, indent=2))