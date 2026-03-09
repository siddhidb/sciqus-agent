from app.tools.adzuna_jobs_tool import adzuna_jobs_tool

if __name__ == "__main__":
    company = "Sciqus Infotech"
    print(f"Testing Adzuna jobs for: {company}")

    result = adzuna_jobs_tool(company)

    print("\n=== ADZUNA JOBS RESULT ===")
    print("Total jobs:", len(result.get("results", [])))

    for job in result.get("results", [])[:5]:
        print("-" * 40)
        print("Title:", job.get("title"))
        print("Company:", job.get("company"))
        print("Location:", job.get("location"))
        print("Apply:", job.get("redirect_url"))
