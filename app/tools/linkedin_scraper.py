import requests
from bs4 import BeautifulSoup

def scrape_linkedin_posts(company_slug: str, limit: int = 3):
    """
    Scrapes public LinkedIn company posts page
    DEV / EDUCATIONAL PURPOSE ONLY
    """

    url = f"https://www.linkedin.com/company/{company_slug}/posts/"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Accept": "text/html",
        "Referer": "https://www.google.com/"
    }

    response = requests.get(url, headers=headers, timeout=15)

    if response.status_code != 200:
        raise Exception(f"LinkedIn blocked request ({response.status_code})")

    soup = BeautifulSoup(response.text, "html.parser")

    posts = []

    # LinkedIn uses <span> and <div> with dynamic classes
    text_blocks = soup.find_all("span")

    for block in text_blocks:
        text = block.get_text(strip=True)

        if len(text) > 100 and "http" not in text:
            posts.append(text)

        if len(posts) >= limit:
            break

    return posts
