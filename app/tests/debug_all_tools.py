
import os
from dotenv import load_dotenv
load_dotenv(override=True)

from app.tools.serpapi_tool import serpapi_search
from app.tools.news_tool import fetch_news
from app.tools.jobs_tool import fetch_jobs
from app.tools.company_scraper_tool import company_scraper_tool
from signals.external_signal_processor import preprocess_external_data
from signals.external_signal_llm import extract_external_signals_llm
from signals.signal_normalizer import normalize_signals

SERPAPI_KEY = os.getenv("SERPAPI_KEY")


def run_all_tools(company):

    print("\n==============================")
    print("🚀 DEBUG RUN FOR:", company)
    print("==============================")

    tool_results = {}
    company_text_blob = ""

    # ---------------- GOOGLE ----------------
    try:
        print("\n🔎 GOOGLE SEARCH")
        results = serpapi_search(company, SERPAPI_KEY, 10)
        print("Results:", len(results))
        tool_results["google"] = {"results": results}

        company_text_blob += " ".join([r.get("title", "") for r in results])

    except Exception as e:
        print("Google error:", e)

    # ---------------- NEWS ----------------
    try:
        print("\n📰 NEWS SEARCH")
        results = fetch_news(company, SERPAPI_KEY)["results"]
        print("Results:", len(results))
        tool_results["news"] = {"results": results}

        company_text_blob += " ".join([r.get("title", "") for r in results])

    except Exception as e:
        print("News error:", e)

    # ---------------- JOBS ----------------
    try:
        print("\n💼 JOB SEARCH")
        results = fetch_jobs(company, SERPAPI_KEY)["results"]
        print("Results:", len(results))
        tool_results["jobs"] = {"results": results}

        company_text_blob += " ".join([r.get("title", "") for r in results])

    except Exception as e:
        print("Jobs error:", e)

    # ---------------- SCRAPER ----------------
    try:
        print("\n🌐 COMPANY SCRAPER")
        results = company_scraper_tool(f"https://{company}.com")["results"]
        print("Results:", len(results))
        tool_results["scraper"] = {"results": results}

        company_text_blob += " ".join(results)

    except Exception as e:
        print("Scraper error:", e)

    # ---------------- GLASSDOOR ----------------
    try:
        print("\n⭐ GLASSDOOR SEARCH")
        from app.tools.glassdoor_tool import fetch_glassdoor_info

        results = fetch_glassdoor_info(company, SERPAPI_KEY)["results"]
        print("Results:", len(results))
        tool_results["glassdoor"] = {"results": results}

        company_text_blob += " ".join([r.get("summary", "") for r in results])

    except Exception as e:
        print("Glassdoor error:", e)

    # ---------------- BUILTWITH ----------------
    try:
        print("\n🧰 BUILTWITH")
        from app.tools.builtwith_tool import builtwith_tool

        tech = builtwith_tool(f"https://{company}.com")["results"]
        print("Results:", len(tech))
        tool_results["builtwith"] = {"results": tech}

        company_text_blob += " ".join(tech)

    except Exception as e:
        print("BuiltWith error:", e)

    # ---------------- HN ----------------
    try:
        print("\n💬 HACKER NEWS")
        from app.tools.hn_forum_tool import hn_forum_tool

        hn = hn_forum_tool(company)["results"]
        print("Results:", len(hn))
        tool_results["hn"] = {"results": hn}

        company_text_blob += " ".join([r.get("title", "") for r in hn])

    except Exception as e:
        print("HN error:", e)

    # ---------------- EVIDENCE ----------------
    print("\n📊 STRUCTURED EVIDENCE")
    print("--------------------------------")

    evidence = preprocess_external_data(tool_results)

    for section, values in evidence.items():
        print(f"\n{section}")
        for k, v in values.items():
            print(f"   {k:20}: {v}")

    # ---------------- SIGNALS ----------------
    print("\n🧠 EXTERNAL SIGNALS")
    print("--------------------------------")

    signals = extract_external_signals_llm(company, tool_results)

    raw_dict = {}

    for name, data in signals.items():
        label = data.get("label", "UNKNOWN")
        reason = data.get("reason", "")
        raw_dict[name] = label
        print(f"{name:25} → {label:10} | {reason}")

    # ---------------- NORMALIZE ----------------
    normalized = normalize_signals(raw_dict)

    print("\n📊 NORMALIZED EXTERNAL SIGNALS")
    print("--------------------------------")
    for k, v in normalized.items():
        print(f"{k:25} → {v}")

    # ✅ IMPORTANT RETURN FOR WORKFLOW
    return {
        "raw": raw_dict,
        "normalized": normalized,
        "tool_results": tool_results,
        "company_text": company_text_blob[:5000]
    }


if __name__ == "__main__":
    company = input("Enter company name: ").strip().lower()
    run_all_tools(company)