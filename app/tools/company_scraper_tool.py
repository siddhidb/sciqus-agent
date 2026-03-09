# # import requests
# # from bs4 import BeautifulSoup
# # from urllib.parse import urljoin, urlparse

# # # ==============================
# # # CONFIG
# # # ==============================

# # MAX_DEPTH = 5         # prevents infinite crawling
# # MAX_PAGES = 30         # hard stop for safety
# # REQUEST_TIMEOUT = 10

# # HEADERS = {
# #     "User-Agent": "Expansion-Scraper/1.0"
# # }

# # PRIORITY_PATHS = [
# #     "/careers",
# #     "/jobs",
# #     "/news",
# #     "/newsroom",
# #     "/press","/contact us","/solutions" ,"/other products","/products" ,"/AMS"

# # ]

# # # ==============================
# # # EXPANSION SIGNAL KEYWORDS
# # # ==============================

# # EXPANSION_SIGNALS = {
# #     "hiring": [
# #         "we're hiring",
# #         "join our team",
# #         "open roles",
# #         "careers",
# #         "job openings"
# #     ],
# #     "growth": [
# #         "expanding",
# #         "scaling",
# #         "rapid growth"
# #     ],
# #     "location": [
# #         "new office",
# #         "new location",
# #         "global expansion"
# #     ],
# #     "funding": [
# #         "series a",
# #         "series b",
# #         "funding",
# #         "investment",
# #         "raised"
# #     ]
# # }

# # # ==============================
# # # HELPERS
# # # ==============================

# # def _same_domain(base_url, target_url):
# #     return urlparse(base_url).netloc == urlparse(target_url).netloc


# # def _extract_signals(text: str):
# #     text = text.lower()
# #     found = {}

# #     for signal, keywords in EXPANSION_SIGNALS.items():
# #         matches = [k for k in keywords if k in text]
# #         if matches:
# #             found[signal] = matches

# #     return found

# # def _filter_results_by_query(results, query: str):
# #     query = query.lower()
# #     filtered = []

# #     for item in results:
# #         for signal_type, keywords in item["signals"].items():
# #             if query in signal_type or any(query in k for k in keywords):
# #                 filtered.append(item)
# #                 break

# #     return filtered


# # # ==============================
# # # CORE SCRAPER (SAFE)
# # # ==============================

# # def _scrape_page(url, base_url, visited, depth):
# #     # --- STOP CONDITIONS ---
# #     if depth > MAX_DEPTH:
# #         return []

# #     if len(visited) >= MAX_PAGES:
# #         return []

# #     if url in visited:
# #         return []

# #     visited.add(url)
# #     results = []

# #     try:
# #         response = requests.get(
# #             url,
# #             headers=HEADERS,
# #             timeout=REQUEST_TIMEOUT,
# #             allow_redirects=True
# #         )
# #         response.raise_for_status()
# #     except Exception:
# #         return []

# #     print(f"[SCRAPING] {response.url}")

# #     soup = BeautifulSoup(response.text, "lxml")
# #     text = soup.get_text(separator=" ")

# #     # detect expansion signals
# #     signals = _extract_signals(text)
# #     if signals:
# #         results.append({
# #             "source": "company_website",
# #             "url": response.url,
# #             "signals": signals
# #         })

# #     # crawl internal links
# #     for a in soup.find_all("a", href=True):
# #         next_url = urljoin(response.url, a["href"])

# #         if _same_domain(base_url, next_url):
# #             results.extend(
# #                 _scrape_page(
# #                     next_url,
# #                     base_url,
# #                     visited,
# #                     depth + 1
# #                 )
# #             )

# #     return results


# # # ==============================
# # # TOOL ENTRY POINT (MCP)
# # # ==============================

# # def company_scraper_tool(company_url: str, query: str | None = None):
# #     """
# #     MCP Tool:
# #     Scrapes company website and extracts expansion signals
# #     """
# #     visited = set()
# #     all_results = []

# #     # 1️⃣ Priority pages first
# #     for path in PRIORITY_PATHS:
# #         url = urljoin(company_url, path)
# #         all_results.extend(
# #             _scrape_page(url, company_url, visited, depth=0)
# #         )

# #     # 2️⃣ Homepage crawl
# #     all_results.extend(
# #         _scrape_page(company_url, company_url, visited, depth=0)
# #     )

# #     return {
# #         "tool": "company_scraper_tool",
# #         "company_url": company_url,
# #         "pages_scraped": len(visited),
# #         "results": all_results
# #     }


# # # ==============================
# # # LOCAL TEST (TERMINAL)
# # # ==============================

# # # if __name__ == "__main__":
# # #     result = company_scraper_tool("https://stripe.com")
# # #     print(result)
# import requests
# from bs4 import BeautifulSoup
# from urllib.parse import urljoin, urlparse
# from collections import deque

# MAX_PAGES = 30
# REQUEST_TIMEOUT = 10

# HEADERS = {
#     "User-Agent": "Company-Intelligence-Agent/1.0"
# }

# # pages that often contain important company info
# PRIORITY_PATHS = [
#     "/careers",
#     "/jobs",
#     "/about",
#     "/products",
#     "/solutions",
#     "/news",
#     "/blog",
#     "/press"
# ]


# def same_domain(base, target):
#     return urlparse(base).netloc == urlparse(target).netloc


# def clean_text(html):

#     soup = BeautifulSoup(html, "lxml")

#     for tag in soup(["script", "style", "noscript"]):
#         tag.decompose()

#     text = soup.get_text(separator=" ")
#     text = " ".join(text.split())

#     return text


# def scrape_page(url):

#     try:

#         res = requests.get(
#             url,
#             headers=HEADERS,
#             timeout=REQUEST_TIMEOUT
#         )

#         res.raise_for_status()

#         text = clean_text(res.text)

#         soup = BeautifulSoup(res.text, "lxml")

#         links = [
#             a["href"]
#             for a in soup.find_all("a", href=True)
#         ]

#         return text, links

#     except Exception:

#         return "", []


# def company_scraper_tool(company_url: str):

#     visited = set()
#     queue = deque()

#     pages = []
#     page_texts = []

#     # start with priority pages
#     for path in PRIORITY_PATHS:
#         queue.append(urljoin(company_url, path))

#     queue.append(company_url)

#     while queue and len(visited) < MAX_PAGES:

#         url = queue.popleft()

#         if url in visited:
#             continue

#         if not same_domain(company_url, url):
#             continue

#         visited.add(url)

#         print(f"🌐 Scraping: {url}")

#         text, links = scrape_page(url)

#         if text:

#             page_texts.append(text[:5000])

#             pages.append({
#                 "url": url,
#                 "content_preview": text[:300]
#             })

#         for link in links:

#             next_url = urljoin(url, link)

#             if next_url not in visited:
#                 queue.append(next_url)

#     return {
#         "type": "company_scraper",
#         "pages_scraped": len(visited),
#         "pages": pages,
#         "text_content": page_texts
#     }
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque

MAX_PAGES = 30
REQUEST_TIMEOUT = 10

HEADERS = {
    "User-Agent": "Company-Intelligence-Agent/1.0"
}

# pages that often contain important company info
PRIORITY_PATHS = [
    "/careers",
    "/jobs",
    "/about",
    "/products",
    "/solutions",
    "/news",
    "/blog",
    "/press"
]


def same_domain(base, target):
    return urlparse(base).netloc == urlparse(target).netloc


def clean_text(html):

    soup = BeautifulSoup(html, "lxml")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator=" ")
    text = " ".join(text.split())

    return text


def scrape_page(url):

    try:

        res = requests.get(
            url,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT
        )

        res.raise_for_status()

        text = clean_text(res.text)[:600]

        soup = BeautifulSoup(res.text, "lxml")

        links = [
            a["href"]
            for a in soup.find_all("a", href=True)
        ]

        return text, links

    except Exception:

        return "", []


def company_scraper_tool(company_url: str):

    visited = set()
    queue = deque()

    pages = []
    page_texts = []

    # start with priority pages
    for path in PRIORITY_PATHS:
        queue.append(urljoin(company_url, path))

    queue.append(company_url)

    while queue and len(visited) < MAX_PAGES:

        url = queue.popleft()

        if url in visited:
            continue

        if not same_domain(company_url, url):
            continue

        visited.add(url)

        print(f"🌐 Scraping: {url}")

        text, links = scrape_page(url)

        if text:

            page_texts.append(text[:5000])

            pages.append({
                "url": url,
                "content_preview": text[:300]
            })

        for link in links:

            next_url = urljoin(url, link)

            if next_url not in visited:
                queue.append(next_url)

    return {
        "type": "company_scraper",
        "pages_scraped": len(visited),
        "pages": pages,
        "text_content": page_texts
    }