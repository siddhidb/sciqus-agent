from app.tools.serpapi_tool import serpapi_search

def fetch_linkedin_posts(company: str):
    query = f"site:linkedin.com/company {company}"
    results = serpapi_search(query)

    posts = []
    for r in results[:3]:
        posts.append(f"{r.get('title')} — {r.get('snippet')}")

    return posts
