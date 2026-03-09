# def format_list(title, items, max_items=5):
#     if not items:
#         return f"{title}: No public data found."

#     formatted = "\n".join(
#         f"- {str(item)}" for item in items[:max_items]
#     )
#     return f"{title}:\n{formatted}"



# def format_list(title, items):
#     if not items:
#         return f"{title}:\n- Insufficient public data\n"

#     lines = []
#     for item in items:
#         if isinstance(item, dict):
#             text = " | ".join(
#                 str(v) for v in item.values() if v
#             )
#         else:
#             text = str(item)

#         lines.append(f"- {text}")

#     return f"{title}:\n" + "\n".join(lines) + "\n"


# def format_section(title, items):
#     if not items:
#         return f"{title}: No public data available."
#     text = "\n".join([str(i) for i in items[:10]])
#     return f"{title}:\n{text}"
# app/utils/formatters.py

def format_section(title, items):
    """
    Safely formats any tool output into readable text.
    Prevents slice errors permanently.
    """

    if items is None:
        return f"{title}: No public data available."

    # ✅ If tool returns string
    if isinstance(items, str):
        return f"{title}:\n{items}"

    # ✅ If tool returns dict
    if isinstance(items, dict):
        return f"{title}:\n" + "\n".join(
            f"{k}: {v}" for k, v in items.items()
        )

    # ✅ If tool returns list
    if isinstance(items, list):
        if not items:
            return f"{title}: No public data available."
        return f"{title}:\n" + "\n".join(
            str(item) for item in items[:10]
        )

    # ✅ Fallback
    return f"{title}: No public data available."
def extract_links(results: dict) -> list:
    """
    Collect unique external links from all agent outputs
    """

    links = set()

    # ---- GOOGLE ----
    google = results.get("google")
    if isinstance(google, dict):
        for link in google.get("external_links", []):
            if isinstance(link, str):
                links.add(link)

        if google.get("official_website"):
            links.add(google["official_website"])

    # ---- JOBS ----
    jobs = results.get("jobs", [])
    if isinstance(jobs, list):
        for job in jobs:
            if isinstance(job, dict) and job.get("link"):
                links.add(job["link"])

    # ---- NEWS ----
    news = results.get("news", [])
    if isinstance(news, list):
        for article in news:
            if isinstance(article, dict) and article.get("link"):
                links.add(article["link"])

    # ---- GLASSDOOR ----
    glassdoor = results.get("glassdoor", [])
    if isinstance(glassdoor, list):
        for review in glassdoor:
            if isinstance(review, dict) and review.get("link"):
                links.add(review["link"])

    return list(links)
