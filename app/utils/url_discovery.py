# import requests
# from bs4 import BeautifulSoup
# from urllib.parse import urljoin

# CAREERS_HINTS = ["careers", "jobs", "join-us", "work-with-us"]
# NEWS_HINTS = ["news", "blog", "press", "media"]

# HEADERS = {"User-Agent": "Mozilla/5.0"}

# def discover_company_urls(company: str):
#     base_domains = [
#         f"https://{company.lower().replace(' ', '')}.com",
#         f"https://www.{company.lower().replace(' ', '')}.com"
#     ]

#     careers_url = None
#     newsroom_url = None

#     for base in base_domains:
#         try:
#             r = requests.get(base, headers=HEADERS, timeout=10)
#             if r.status_code != 200:
#                 continue

#             soup = BeautifulSoup(r.text, "html.parser")

#             for a in soup.find_all("a", href=True):
#                 href = a["href"].lower()
#                 full_url = urljoin(base, a["href"])

#                 if not careers_url and any(k in href for k in CAREERS_HINTS):
#                     careers_url = full_url

#                 if not newsroom_url and any(k in href for k in NEWS_HINTS):
#                     newsroom_url = full_url

#             if careers_url or newsroom_url:
#                 break

#         except Exception:
#             continue

#     return {
#         "careers_url": careers_url,
#         "newsroom_url": newsroom_url
#     }
