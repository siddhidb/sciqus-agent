# # # def preprocess_external_data(tool_results: dict):
# # #     """
# # #     Reduce raw tool data → small structured evidence
# # #     """

# # #     evidence = {}

# # #     # ---- Hiring evidence ----
# # #     jobs = tool_results.get("jobs", {}).get("results", [])
# # #     evidence["job_postings_count"] = len(jobs)

# # #     # ---- News evidence ----
# # #     news = tool_results.get("news", {}).get("results", [])
# # #     evidence["news_count"] = len(news)

# # #     # ---- Expansion evidence ----
# # #     expansion = tool_results.get("expansion_signal", {}).get("results", [])
# # #     evidence["expansion_pages"] = len(expansion)

# # #     # ---- Tech evidence ----
# # #     tech = tool_results.get("builtwith", {}).get("results", [])
# # #     evidence["tech_items"] = len(tech)

# # #     return evidence

# # # signals/external_signal_processor.py

# # from typing import Dict, Any, List


# # def safe_len(data):
# #     """Safe length check"""
# #     if isinstance(data, list):
# #         return len(data)
# #     return 0


# # def top_titles(results: List[dict], limit=5):
# #     """Extract short titles to reduce tokens"""
# #     titles = []
# #     for r in results[:limit]:
# #         title = r.get("title") or r.get("snippet") or ""
# #         titles.append(title[:120])
# #     return titles
# # def preprocess_external_data(tool_results: Dict[str, Any]) -> Dict[str, Any]:
# #     tool_results = tool_results or {}

# #     jobs = tool_results.get("jobs", {}).get("results", [])
# #     adzuna = tool_results.get("adzuna_expansion", {}).get("results", [])
# #     news = tool_results.get("news", {}).get("results", [])
# #     expansion = tool_results.get("expansion_signal", {}).get("results", [])
# #     tech = tool_results.get("builtwith", {}).get("results", [])
# #     glassdoor = tool_results.get("glassdoor", {}).get("results", [])

# #     total_jobs = len(jobs) + len(adzuna)

# #     evidence = {
# #         "job_postings_count": total_jobs,
# #         "adzuna_job_count": len(adzuna),
# #         "news_count": len(news),
# #         "expansion_pages": len(expansion),
# #         "tech_items_detected": len(tech),
# #         "glassdoor_reviews_found": len(glassdoor),

# #         "sample_job_titles": top_titles(jobs + adzuna),
# #         "sample_news_titles": top_titles(news),
# #     }

# #     return evidence

# # # def preprocess_external_data(tool_results: Dict[str, Any]) -> Dict[str, Any]:
# # #     """
# # #     Reduce raw tool data → small structured evidence
# # #     This prevents hallucinations + token overflow.
# # #     """

# # #     tool_results = tool_results or {}

# # #     jobs = tool_results.get("jobs", {}).get("results", [])
# # #     news = tool_results.get("news", {}).get("results", [])
# # #     expansion = tool_results.get("expansion_signal", {}).get("results", [])
# # #     tech = tool_results.get("builtwith", {}).get("results", [])
# # #     glassdoor = tool_results.get("glassdoor", {}).get("results", [])
# # #     adzuna = tool_results.get("adzuna_expansion", {}).get("results", [])

# # #     evidence = {
# # #         # ---- COUNTS ----
# # #         "job_postings_count": safe_len(jobs),
# # #         "adzuna_job_count": safe_len(adzuna),
# # #         "news_count": safe_len(news),
# # #         "expansion_pages": safe_len(expansion),
# # #         "tech_items_detected": safe_len(tech),
# # #         "glassdoor_reviews_found": safe_len(glassdoor),

# # #         # ---- SMALL TEXT SAMPLES ----
# # #         "sample_job_titles": top_titles(jobs),
# # #         "sample_news_titles": top_titles(news),
# # #         "sample_expansion_pages": [
# # #             x.get("url", "")[:120] for x in expansion[:3]
# # #         ],
# # #     }

# # #     return evidence

# from typing import Dict, Any, List


# def safe_len(data):
#     return len(data) if isinstance(data, list) else 0


# def top_titles(results: List[dict], limit=5):
#     titles = []
#     for r in results[:limit]:
#         title = r.get("title") or r.get("snippet") or ""
#         titles.append(title[:120])
#     return titles


# def preprocess_external_data(tool_results: Dict[str, Any]) -> Dict[str, Any]:
#     """
#     Convert raw tool data → structured grouped evidence
#     """

#     tool_results = tool_results or {}

#     jobs = tool_results.get("jobs", {}).get("results", [])
#     adzuna = tool_results.get("adzuna_expansion", {}).get("results", [])
#     news = tool_results.get("news", {}).get("results", [])
#     expansion = tool_results.get("expansion_signal", {}).get("results", [])
#     tech = tool_results.get("builtwith", {}).get("results", [])
#     hn = tool_results.get("hn_forum", {}).get("results", [])
#     glassdoor = tool_results.get("glassdoor", {}).get("results", [])

#     evidence = {
#         "Hiring": {
#             "jobs": safe_len(jobs),
#             "adzuna_jobs": safe_len(adzuna),
#             "sample_jobs": top_titles(jobs + adzuna),
#         },

#         "Expansion": {
#             "pages": safe_len(expansion),
#         },

#         "News": {
#             "articles": safe_len(news),
#             "sample_news": top_titles(news),
#         },

#         "Technology": {
#             "tech_items": safe_len(tech),
#         },

#         "Developer": {
#             "hn_mentions": safe_len(hn),
#             "glassdoor_reviews": safe_len(glassdoor),
#         }
#     }

#     return evidence

from typing import Dict, Any, List


def safe_len(data):
    return len(data) if isinstance(data, list) else 0


def top_titles(results: List[dict], limit=5):
    titles = []
    for r in results[:limit]:
        title = r.get("title") or r.get("snippet") or ""
        titles.append(title[:120])
    return titles


def preprocess_external_data(tool_results: Dict[str, Any]) -> Dict[str, Any]:

    tool_results = tool_results or {}

    jobs = tool_results.get("jobs", {}).get("results", [])
    adzuna = tool_results.get("adzuna", {}).get("results", [])
    news = tool_results.get("news", {}).get("results", [])
    glassdoor = tool_results.get("glassdoor", {}).get("results", [])

    job_count = safe_len(jobs) + safe_len(adzuna)
    news_count = safe_len(news)
    review_count = safe_len(glassdoor)

    evidence = {

        "Hiring": {
            "summary": f"The company currently has {job_count} active job openings.",
            "jobs": job_count,
            "sample_jobs": top_titles(jobs + adzuna),
        },

        "News": {
            "summary": f"There are {news_count} recent news articles mentioning the company.",
            "articles": news_count,
            "sample_news": top_titles(news),
        },

        "Developer": {
            "summary": f"The company has {review_count} developer or employee reviews on Glassdoor.",
            "glassdoor_reviews": review_count,
        },

        "Technology": {
            "summary": "Technology stack and product descriptions extracted from company website.",
        },

        "Expansion": {
            "summary": "Company operational footprint inferred from website pages and hiring activity.",
        }

    }

    return evidence