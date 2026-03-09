# # # # # def format_response(decision, tool_results):
# # # # #     intent = decision["intent"]

# # # # #     response = {
# # # # #         "company": decision["company"],
# # # # #         "intent": intent,
# # # # #         "sections": []
# # # # #     }

# # # # #     # ==========================
# # # # #     # JOBS / HIRING
# # # # #     # ==========================
# # # # #     if intent in ["jobs", "hiring"]:
# # # # #         jobs = tool_results.get("adzuna_expansion", [])

# # # # #         response["sections"].append({
# # # # #             "title": "Open Job Positions",
# # # # #             "items": [
# # # # #                 {
# # # # #                     "title": j.get("title"),
# # # # #                     "company": j.get("company"),
# # # # #                     "location": j.get("location"),
# # # # #                     "apply_link": j.get("redirect_url")
# # # # #                 }
# # # # #                 for j in jobs[:10]
# # # # #             ]
# # # # #         })

# # # # #     # ==========================
# # # # #     # EXPANSION
# # # # #     # ==========================
# # # # #     if intent == "expansion":
# # # # #         response["sections"].append({
# # # # #             "title": "Expansion Signals (Company Website)",
# # # # #             "items": [
# # # # #                 {
# # # # #                     "url": r.get("url"),
# # # # #                     "signals": r.get("signals")
# # # # #                 }
# # # # #                 for r in tool_results.get("expansion_signal", [])
# # # # #             ]
# # # # #         })

# # # # #         jobs = tool_results.get("adzuna_expansion", [])
# # # # #         if jobs:
# # # # #             response["sections"].append({
# # # # #                 "title": "Hiring Indicates Growth",
# # # # #                 "items": [
# # # # #                     {
# # # # #                         "title": j.get("title"),
# # # # #                         "location": j.get("location"),
# # # # #                         "apply_link": j.get("redirect_url")
# # # # #                     }
# # # # #                     for j in jobs[:5]
# # # # #                 ]
# # # # #             })

# # # # #     # ==========================
# # # # #     # NEWS
# # # # #     # ==========================
# # # # #     if intent == "news":
# # # # #         response["sections"].append({
# # # # #             "title": "Recent News",
# # # # #             "items": tool_results.get("news", [])[:5]
# # # # #         })

# # # # #     # ==========================
# # # # #     # OVERVIEW
# # # # #     # ==========================
# # # # #     if intent == "overview":
# # # # #         response["sections"].append({
# # # # #             "title": "Company Overview",
# # # # #             "items": tool_results.get("google", [])
# # # # #         })

# # # # #     return response
# # # # def format_response(decision, tool_results):
# # # #     intent = decision["intent"]

# # # #     response = {
# # # #         "company": decision["company"],
# # # #         "intent": intent,
# # # #         "sections": []
# # # #     }

# # # #     # Helper: safely extract results list
# # # #     def get_results(tool_name):
# # # #         payload = tool_results.get(tool_name, {})
# # # #         results = payload.get("results", [])
# # # #         return results if isinstance(results, list) else []

# # # #     # ==========================
# # # #     # JOBS / HIRING
# # # #     # ==========================
# # # #     if intent in ["jobs", "hiring"]:
# # # #         jobs = get_results("adzuna_expansion")

# # # #         if jobs:
# # # #             response["sections"].append({
# # # #                 "title": "Open Job Positions",
# # # #                 "items": [
# # # #                     {
# # # #                         "title": j.get("title"),
# # # #                         "company": j.get("company"),
# # # #                         "location": j.get("location"),
# # # #                         "apply_link": j.get("redirect_url") or j.get("url")
# # # #                     }
# # # #                     for j in jobs[:10]
# # # #                     if isinstance(j, dict)
# # # #                 ]
# # # #             })

# # # #     # ==========================
# # # #     # EXPANSION
# # # #     # ==========================
# # # #     # if intent == "expansion":
# # # #     #     expansion = get_results("expansion_signal")

# # # #     #     if expansion:
# # # #     #         response["sections"].append({
# # # #     #             "title": "Expansion Signals (Company Website)",
# # # #     #             "items": [
# # # #     #                 {
# # # #     #                     "url": r.get("url"),
# # # #     #                     "signals": r.get("signals")
# # # #     #                 }
# # # #     #                 for r in expansion
# # # #     #                 if isinstance(r, dict)
# # # #     #             ]
# # # #     #         })

# # # #     #     jobs = get_results("adzuna_expansion")
# # # #     #     if jobs:
# # # #     #         response["sections"].append({
# # # #     #             "title": "Hiring Indicates Growth",
# # # #     #             "items": [
# # # #     #                 {
# # # #     #                     "title": j.get("title"),
# # # #     #                     "location": j.get("location"),
# # # #     #                     "apply_link": j.get("redirect_url") or j.get("url")
# # # #     #                 }
# # # #     #                 for j in jobs[:5]
# # # #     #                 if isinstance(j, dict)
# # # #         #             ]
# # # #         #         })
# # # #     if intent == "expansion":
# # # #         expansion = get_results("expansion_signal")
# # # #         jobs = get_results("adzuna_expansion")

# # # #         if expansion:
# # # #             response["sections"].append({
# # # #                 "title": "Expansion Signals (Company Website)",
# # # #                 "items": [
# # # #                     {
# # # #                         "url": r.get("url"),
# # # #                         "signals": r.get("signals")
# # # #                     }
# # # #                     for r in expansion
# # # #                     if isinstance(r, dict)
# # # #                 ]
# # # #             })
# # # #         else:
# # # #             response["sections"].append({
# # # #                 "title": "Expansion Signals (Company Website)",
# # # #                 "items": [],
# # # #                 "note": "No explicit expansion signals were found on the company's official website."
# # # #             })

# # # #         if jobs:
# # # #             response["sections"].append({
# # # #                 "title": "Hiring Indicates Growth",
# # # #                 "items": [
# # # #                     {
# # # #                         "title": j.get("title"),
# # # #                         "location": j.get("location"),
# # # #                         "apply_link": j.get("redirect_url")
# # # #                     }
# # # #                     for j in jobs[:5]
# # # #                     if isinstance(j, dict)
# # # #                 ]
# # # #             })
# # # #         else:
# # # #             response["sections"].append({
# # # #                 "title": "Hiring Activity",
# # # #                 "items": [],
# # # #                 "note": "No active job postings were found that indicate current expansion."
# # # #             })

# # # #     # ==========================
# # # #     # NEWS
# # # #     # ==========================
# # # #     if intent == "news":
# # # #         news = get_results("news")

# # # #         if news:
# # # #             response["sections"].append({
# # # #                 "title": "Recent News",
# # # #                 "items": [
# # # #                     {
# # # #                         "title": n.get("title"),
# # # #                         "snippet": n.get("snippet"),
# # # #                         "link": n.get("link") or n.get("url")
# # # #                     }
# # # #                     for n in news[:5]
# # # #                     if isinstance(n, dict)
# # # #                 ]
# # # #             })

# # # #     # ==========================
# # # #     # OVERVIEW
# # # #     # ==========================
# # # #     if intent == "overview":
# # # #         overview = get_results("google")

# # # #         if overview:
# # # #             response["sections"].append({
# # # #                 "title": "Company Overview",
# # # #                 "items": overview
# # # #             })

# # # #     return response
# # # def format_response(decision, tool_results):
# # #     intent = decision["intent"]

# # #     response = {
# # #         "company": decision["company"],
# # #         "intent": intent,
# # #         "sections": []
# # #     }

# # #     def get_results(tool_name):
# # #         payload = tool_results.get(tool_name, {})
# # #         results = payload.get("results", [])
# # #         return results if isinstance(results, list) else []

# # #     # ==========================
# # #     # EXPANSION
# # #     # ==========================
# # #     if intent == "expansion":

# # #         # ---- Website expansion signals
# # #         expansion = get_results("expansion_signal")
# # #         if expansion:
# # #             response["sections"].append({
# # #                 "title": "Expansion Signals (Company Website)",
# # #                 "items": [
# # #                     {
# # #                         "title": "Expansion signal found",
# # #                         "snippet": ", ".join(
# # #                             f"{k}: {', '.join(v)}"
# # #                             for k, v in r.get("signals", {}).items()
# # #                         ),
# # #                         "link": r.get("url")
# # #                     }
# # #                     for r in expansion
# # #                     if isinstance(r, dict)
# # #                 ]
# # #             })
# # #         else:
# # #             response["sections"].append({
# # #                 "title": "Expansion Signals (Company Website)",
# # #                 "items": [],
# # #                 "note": "No explicit expansion signals found on the official website."
# # #             })

# # #         # ---- Adzuna hiring → rendered like news
# # #         jobs = get_results("adzuna_expansion")
# # #         if jobs:
# # #             response["sections"].append({
# # #                 "title": "Hiring Activity (Adzuna)",
# # #                 "items": [
# # #                     {
# # #                         "title": j.get("title"),
# # #                         "snippet": f"{j.get('company')} · {j.get('location')}",
# # #                         "link": j.get("redirect_url")
# # #                     }
# # #                     for j in jobs[:10]
# # #                     if isinstance(j, dict)
# # #                 ]
# # #             })
# # #         else:
# # #             response["sections"].append({
# # #                 "title": "Hiring Activity (Adzuna)",
# # #                 "items": [],
# # #                 "note": "No active job postings found on Adzuna."
# # #             })

# # #     # ==========================
# # #     # NEWS
# # #     # ==========================
# # #     if intent == "news":
# # #         news = get_results("news")
# # #         if news:
# # #             response["sections"].append({
# # #                 "title": "Recent News",
# # #                 "items": [
# # #                     {
# # #                         "title": n.get("title"),
# # #                         "snippet": n.get("snippet"),
# # #                         "link": n.get("link") or n.get("url")
# # #                     }
# # #                     for n in news[:5]
# # #                     if isinstance(n, dict)
# # #                 ]
# # #             })

# # #     # ==========================
# # #     # OVERVIEW
# # #     # ==========================
# # #     if intent == "overview":
# # #         overview = get_results("google")
# # #         if overview:
# # #             response["sections"].append({
# # #                 "title": "Company Overview",
# # #                 "items": overview
# # #             })

# # #     return response
# # def format_response(decision, tool_results):
# #     intent = decision["intent"]

# #     response = {
# #         "company": decision["company"],
# #         "intent": intent,
# #         "sections": []
# #     }

# #     # --------------------------
# #     # Helper: safe result fetch
# #     # --------------------------
# #     def get_results(tool_name):
# #         payload = tool_results.get(tool_name, {})
# #         results = payload.get("results", [])
# #         return results if isinstance(results, list) else []

# #     # ==========================
# #     # EXPANSION
# #     # ==========================
# #     if intent == "expansion":

# #         # ---- Website expansion signals (news-style)
# #         expansion = get_results("expansion_signal")
# #         if expansion:
# #             response["sections"].append({
# #                 "title": "Expansion Signals (Company Website)",
# #                 "items": [
# #                     {
# #                         "title": "Expansion signal detected",
# #                         "snippet": ", ".join(
# #                             f"{k}: {', '.join(v)}"
# #                             for k, v in r.get("signals", {}).items()
# #                         ) or "Signals related to company growth or expansion.",
# #                         "link": r.get("url")
# #                     }
# #                     for r in expansion
# #                     if isinstance(r, dict) and r.get("url")
# #                 ]
# #             })
# #         else:
# #             response["sections"].append({
# #                 "title": "Expansion Signals (Company Website)",
# #                 "items": [],
# #                 "note": "No explicit expansion signals were found on the official website."
# #             })

# #         # ---- Adzuna hiring activity (news-style)
# #         jobs = get_results("adzuna_expansion")
# #         if jobs:
# #             response["sections"].append({
# #                 "title": "Hiring Activity (Adzuna)",
# #                 "items": [
# #                     {
# #                         "title": j.get("title") or "Job opening",
# #                         "snippet": f"{j.get('company', 'Unknown company')} · {j.get('location', 'Unknown location')}",
# #                         "link": j.get("redirect_url")
# #                     }
# #                     for j in jobs[:10]
# #                     if isinstance(j, dict) and j.get("redirect_url")
# #                 ]
# #             })
# #         else:
# #             response["sections"].append({
# #                 "title": "Hiring Activity (Adzuna)",
# #                 "items": [],
# #                 "note": "No active job postings were found on Adzuna."
# #             })

# #     # ==========================
# #     # NEWS
# #     # ==========================
# #     if intent == "news":
# #         news = get_results("news")
# #         if news:
# #             response["sections"].append({
# #                 "title": "Recent News",
# #                 "items": [
# #                     {
# #                         "title": n.get("title") or "News article",
# #                         "snippet": n.get("snippet") or "Related news about the company.",
# #                         "link": n.get("link") or n.get("url")
# #                     }
# #                     for n in news[:5]
# #                     if isinstance(n, dict) and (n.get("link") or n.get("url"))
# #                 ]
# #             })

# #     # ==========================
# #     # OVERVIEW
# #     # ==========================
# #     if intent == "overview":
# #         overview = get_results("google")
# #         if overview:
# #             response["sections"].append({
# #                 "title": "Company Overview",
# #                 "items": overview
# #             })

# #     return response
# def format_response(decision, tool_results):
#     intent = decision["intent"]

#     response = {
#         "company": decision["company"],
#         "intent": intent,
#         "sections": []
#     }

#     # --------------------------
#     # Helper
#     # --------------------------
#     def get_results(tool_name):
#         payload = tool_results.get(tool_name, {})
#         results = payload.get("results", [])
#         return results if isinstance(results, list) else []

#     # ==========================
#     # EXPANSION SIGNALS
#     # ==========================
#     expansion = get_results("expansion_signal")
#     if expansion:
#         response["sections"].append({
#             "title": "Expansion Signals (Company Website)",
#             "items": [
#                 {
#                     "title": "Expansion signal detected",
#                     "snippet": ", ".join(
#                         f"{k}: {', '.join(v)}"
#                         for k, v in r.get("signals", {}).items()
#                     ) or "Signals related to company growth or expansion.",
#                     "link": r.get("url")
#                 }
#                 for r in expansion
#                 if isinstance(r, dict) and r.get("url")
#             ]
#         })

#     # ==========================
#     # ADZUNA JOBS (Growth signal)
#     # ==========================
#     jobs = get_results("adzuna_expansion")
#     if jobs:
#         response["sections"].append({
#             "title": "Hiring Activity (Adzuna)",
#             "items": [
#                 {
#                     "title": j.get("title") or "Job opening",
#                     "snippet": f"{j.get('company', 'Unknown company')} · {j.get('location', 'Unknown location')}",
#                     "link": j.get("redirect_url")
#                 }
#                 for j in jobs[:10]
#                 if isinstance(j, dict) and j.get("redirect_url")
#             ]
#         })

#     # ==========================
#     # NEWS
#     # ==========================
#     news = get_results("news")
#     if news:
#         response["sections"].append({
#             "title": "Recent News",
#             "items": [
#                 {
#                     "title": n.get("title") or "News article",
#                     "snippet": n.get("snippet") or "Related news about the company.",
#                     "link": n.get("link") or n.get("url")
#                 }
#                 for n in news[:5]
#                 if isinstance(n, dict) and (n.get("link") or n.get("url"))
#             ]
#         })

#     # ==========================
#     # GOOGLE / OVERVIEW
#     # ==========================
#     google = get_results("google")
#     if google:
#         response["sections"].append({
#             "title": "Company Overview",
#             "items": [
#                 {
#                     "title": g.get("title") or "Company information",
#                     "snippet": g.get("snippet") or "Overview information",
#                     "link": g.get("link") or g.get("url")
#                 }
#                 for g in google[:5]
#                 if isinstance(g, dict)
#             ]
#         })

#     # ==========================
#     # GLASSDOOR
#     # ==========================
#     glassdoor = get_results("glassdoor")
#     if glassdoor:
#         response["sections"].append({
#             "title": "Employee Reviews (Glassdoor)",
#             "items": [
#                 {
#                     "title": g.get("title") or "Employee review",
#                     "snippet": g.get("snippet") or "Employee sentiment and feedback",
#                     "link": g.get("link") or g.get("url")
#                 }
#                 for g in glassdoor[:5]
#                 if isinstance(g, dict)
#             ]
#         })

#     return response

def format_response(decision, tool_results):
    """
    Unified response formatter.
    FIXES:
    - Sources tab showing only News
    - Normalizes all tools into news-style sources
    - Backward compatible with existing UI
    """

    intent = decision.get("intent")

    response = {
        "company": decision.get("company"),
        "intent": intent,
        "sections": [],
        "sources": [],                 # canonical sources
        "news": {"results": []}        # 🔥 UI-COMPATIBILITY HACK
    }

    # --------------------------
    # Helper: safe result fetch
    # --------------------------
    def get_results(tool_name):
        payload = tool_results.get(tool_name, {})
        results = payload.get("results", [])
        return results if isinstance(results, list) else []

    # --------------------------
    # Helper: register source
    # --------------------------
    def register_source(item):
        """
        Registers a source in:
        1. response.sources  (correct design)
        2. response.news.results (legacy UI support)
        """
        response["sources"].append(item)
        response["news"]["results"].append(item)

    # ============================================================
    # EXPANSION SIGNALS (Company Website)
    # ============================================================
    expansion = get_results("expansion_signal")
    if expansion:
        items = []
        for r in expansion:
            if not isinstance(r, dict) or not r.get("url"):
                continue

            snippet = ", ".join(
                f"{k}: {', '.join(v)}"
                for k, v in r.get("signals", {}).items()
            ) or "Signals related to company expansion."

            item = {
                "title": "Expansion signal detected",
                "snippet": snippet,
                "link": r["url"],
                "source_type": "expansion"
            }

            items.append(item)
            register_source(item)

        response["sections"].append({
            "title": "Expansion Signals (Company Website)",
            "items": items
        })

    # ============================================================
    # ADZUNA JOBS (Hiring → Growth)
    # ============================================================
    jobs = get_results("adzuna_expansion")
    if jobs:
        items = []
        for j in jobs[:10]:
            if not isinstance(j, dict) or not j.get("redirect_url"):
                continue

            item = {
                "title": j.get("title", "Job opening"),
                "snippet": f"{j.get('company', 'Unknown company')} · {j.get('location', 'Unknown location')}",
                "link": j["redirect_url"],
                "source_type": "jobs"
            }

            items.append(item)
            register_source(item)

        response["sections"].append({
            "title": "Hiring Activity (Adzuna)",
            "items": items
        })


    # ============================================================
    # TECHNOLOGY STACK (BUILTWITH)
    # ============================================================
    # builtwith = get_results("builtwith")
    # if builtwith:
    #     items = []
    #     for t in builtwith:
    #         item = {
    #             "title": t.get("name", "Technology"),
    #             "snippet": f"{t.get('category') or 'Technology'} · confidence {t.get('confidence')}%",
    #             "link": t.get("website"),
    #             "source_type": "technology"
    #         }
    #         items.append(item)
    #         register_source(item)

    #     response["sections"].append({
    #         "title": "Technology Stack",
    #         "items": items
    #     })
    # ============================================================
    # TECHNOLOGY STACK (BUILTWITH)
    # ============================================================
    builtwith = get_results("builtwith")
    if builtwith:
        items = []
        for t in builtwith:
            item = {
                "title": t.get("name"),
                "snippet": f"{t.get('category')} · confidence {t.get('confidence')}%",
                "link": t.get("website")
            }
            items.append(item)
            register_source(item)

        response["sections"].append({
            "title": "Technology Stack",
            "items": items
        })

    # ============================================================
    # NEWS
    # ============================================================
    news = get_results("news")
    if news:
        items = []
        for n in news[:5]:
            if not isinstance(n, dict):
                continue

            link = n.get("link") or n.get("url")
            if not link:
                continue

            item = {
                "title": n.get("title", "News article"),
                "snippet": n.get("snippet", ""),
                "link": link,
                "source_type": "news"
            }

            items.append(item)
            register_source(item)

        response["sections"].append({
            "title": "Recent News",
            "items": items
        })

    # ============================================================
    # GOOGLE / OVERVIEW
    # ============================================================
    google = get_results("google")
    if google:
        items = []
        for g in google[:5]:
            if not isinstance(g, dict):
                continue

            link = g.get("link") or g.get("url")
            if not link:
                continue

            item = {
                "title": g.get("title", "Company information"),
                "snippet": g.get("snippet", ""),
                "link": link,
                "source_type": "google"
            }

            items.append(item)
            register_source(item)

        response["sections"].append({
            "title": "Company Overview",
            "items": items
        })

    # ============================================================
    # GLASSDOOR
    # ============================================================
    glassdoor = get_results("glassdoor")
    if glassdoor:
        items = []
        for g in glassdoor[:5]:
            if not isinstance(g, dict):
                continue

            link = g.get("link") or g.get("url")
            if not link:
                continue

            item = {
                "title": g.get("title", "Employee review"),
                "snippet": g.get("snippet", ""),
                "link": link,
                "source_type": "glassdoor"
            }

            items.append(item)
            register_source(item)

        response["sections"].append({
            "title": "Employee Reviews (Glassdoor)",
            "items": items
        })

    return response
