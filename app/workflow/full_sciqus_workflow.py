
from app.agents.internal_pdf_agent import extract_internal_signals
from app.tests.debug_all_tools import run_all_tools
from signals.signal_merger import merge_signals
from app.database.company_memory import save_normalized_signals
from signals.win_probability import compute_win_probability
from signals.service_probability_matrix import service_probability_matrix
from app.agents.industry_detector import detect_industry


# -------------------------------------------------
# WHITE-SPACE SCORE
# -------------------------------------------------
def whitespace_score(product_gap, engagement, health, market):
    return round(
        0.3 * product_gap +
        0.2 * engagement +
        0.2 * health +
        0.3 * market,
        2
    )


# -------------------------------------------------
# GET SERVICES FROM USER
# -------------------------------------------------
def get_services_from_user():

    n = int(input("\nHow many services your company offers? "))
    services = [input(f"Service {i+1}: ").lower().strip() for i in range(n)]

    used_n = int(input("\nHow many services customer uses? "))
    used = [input(f"Used Service {i+1}: ").lower().strip() for i in range(used_n)]

    if not services:
        return [], [], [], 0

    missing = list(set(services) - set(used))
    gap_score = len(missing) / len(services)

    print("\nMissing services:", missing)
    print("Product Gap Score:", round(gap_score, 2))

    return services, used, missing, gap_score


# -------------------------------------------------
# FEATURE ENGINEERING
# -------------------------------------------------
def compute_features(merged, gap_score):

    engagement = merged.get("engagement_level", 0.5)
    risk = merged.get("support_risk", 0.5)
    renewal = merged.get("renewal_outlook", 0.5)
    market = merged.get("market_momentum", 0.5)
    hiring = merged.get("hiring_growth", 0.5)

    intent = (engagement + market) / 2
    urgency = (renewal + risk) / 2
    trust = (1 - risk + engagement) / 2
    expansion = (hiring + market) / 2

    return {
        "ws": round(gap_score, 3),
        "intent": round(intent, 3),
        "urgency": round(urgency, 3),
        "trust": round(trust, 3),
        "expansion": round(expansion, 3),
    }


# -------------------------------------------------
# MAIN WORKFLOW
# -------------------------------------------------
def main():

    print("\n🚀 SCIQUS MASTER WORKFLOW TEST\n")

    company = input("Enter company name: ").strip().lower()

    # ---------------- INTERNAL ----------------
    file_path = input("Enter internal doc path: ").strip()
    internal_result = extract_internal_signals(file_path)

    internal_norm = internal_result.get("normalized", {})
    internal_raw = internal_result.get("raw", {})

    print("\n✅ INTERNAL NORMALIZED:", internal_norm)

    # ---------------- EXTERNAL ----------------
    external_result = run_all_tools(company)

    external_norm = external_result.get("normalized", {})
    tool_results = external_result.get("tool_results", {})

    print("\n✅ EXTERNAL NORMALIZED:", external_norm)

    # ---------------- MERGE ----------------
    merged = merge_signals(internal_norm, external_norm)

    print("\n📊 MERGED SIGNALS")
    for k, v in merged.items():
        print(f"{k:25} → {v}")

    # ---------------- SERVICES FROM USER ----------------
    services, bought, missing_services, gap_score = get_services_from_user()

    # ---------------- WHITE-SPACE SCORE ----------------
    engagement = merged.get("engagement_level", 0.5)
    health = merged.get("support_risk", 0.5)
    market = merged.get("market_momentum", 0.5)

    ws_score = whitespace_score(gap_score, engagement, health, market)

    print("\n⭐ WHITE-SPACE SCORE:", ws_score)

    # ---------------- FEATURE ENGINEERING ----------------
    features = compute_features(merged, gap_score)

    print("\n🧠 FEATURES")
    for k, v in features.items():
        print(f"{k:15} → {v}")

    # ---------------- INDUSTRY DETECTION ----------------
    industry = detect_industry(
        company,
        tool_results,
        str(internal_raw)
    )

    print("\n🏭 DETECTED INDUSTRY:", industry)

    # ---------------- WIN PROBABILITY ----------------
    prob = compute_win_probability(features, industry)

    print("\n📈 OVERALL WIN PROBABILITY:", prob)

    # ---------------- SERVICE-WISE MATRIX ----------------
    print("\n===== SERVICE-WISE PROBABILITY MATRIX =====")

    matrix = service_probability_matrix(
        merged,
        features,
        services,
        bought,
        industry
    )

    for service, data in matrix.items():
        print(f"\n{service.upper()}")
        print("  White-Space :", data['whitespace'])
        print("  Probability :", data['probability'])
        print("  Relevance   :", data['relevance'])

    # ---------------- STORE ----------------
    save_normalized_signals(company, merged)
    print("\n✅ Signals saved to DB")

    print("\n🎯 FINAL RESULT")
    print({
        "company": company,
        "missing_services": missing_services,
        "overall_probability": prob
    })


if __name__ == "__main__":
    main()