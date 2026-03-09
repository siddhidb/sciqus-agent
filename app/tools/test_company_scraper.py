from app.tools.company_scraper_tool import company_scraper_tool
import json

if __name__ == "__main__":
    url = "https://infosys.com"   # known company with expansion signals
    result = company_scraper_tool(url)

    print("\n=== COMPANY SCRAPER RESULT ===")
    print("Pages scraped:", result["pages_scraped"])
    print("Signals found:", len(result["results"]))

    for r in result["results"]:
        print("\nURL:", r["url"])
        print("Signals:", r["signals"])
