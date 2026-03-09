
import requests
from app.utils.logger import log

HN_SEARCH_URL = "https://hn.algolia.com/api/v1/search"
HN_COMMENTS_URL = "https://hn.algolia.com/api/v1/search_by_date"


def hn_forum_tool(company: str, run_id: str = None, max_stories: int = 50):
    """
    Fetch Hacker News posts & comments mentioning a company.
    Used for sentiment + discussion analysis.
    """

    log("MCP", f"[HN] Searching Hacker News for {company}", run_id)

    try:
        search_res = requests.get(
            HN_SEARCH_URL,
            params={"query": company, "tags": "story"},
            timeout=15
        )
        search_res.raise_for_status()

        stories = search_res.json().get("hits", [])[:max_stories]
        results = []

        for story in stories:
            story_id = story.get("objectID")
            title = story.get("title")
            url = story.get("url")
            points = story.get("points", 0)
            author = story.get("author")

            # Fetch comments
            comments_res = requests.get(
                HN_COMMENTS_URL,
                params={"tags": f"comment,story_id:{story_id}"},
                timeout=15
            )

            comments = []
            if comments_res.status_code == 200:
                for c in comments_res.json().get("hits", [])[:10]:
                    comments.append(c.get("comment_text"))

            results.append({
                "source": "Hacker News",
                "title": title,
                "url": url,
                "author": author,
                "points": points,
                "comments": comments,
                "company": company
            })

        return {"results": results}

    except Exception as e:
        return {"results": [], "error": str(e)}
