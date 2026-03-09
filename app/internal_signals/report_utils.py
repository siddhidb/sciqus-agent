
def pretty_print(result):
    """
    Pretty print internal signal analysis.
    Works with new structure:
    {
        "raw": {...},
        "normalized": {...}
    }
    """

    print("\n===== INTERNAL SIGNAL REPORT =====\n")

    if not result:
        print("No result")
        return

    if "error" in result:
        print("Error:", result["error"])
        return

    raw = result.get("raw", {})
    normalized = result.get("normalized", {})

    if not raw:
        print("No raw signals found.")
        return

    for key, value in raw.items():

        title = key.replace("_", " ").title()

        # -------- RAW CATEGORY ----------
        if isinstance(value, dict):
            category = value.get("category", "Unknown")
            explanation = value.get("reason") or value.get("explanation", "")
        else:
            category = value
            explanation = ""

        # -------- NORMALIZED ----------
        norm_score = normalized.get(key, "Unknown")

        print(f"{title}: {category}")
        print(f"   Normalized Score: {norm_score}")

        if explanation:
            print(f"   → {explanation}")

        print()