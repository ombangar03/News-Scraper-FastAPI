import requests
from bs4 import BeautifulSoup


#  RTTNews URL Registry
#  Add / remove endpoints here as needed
DEFAULT_DESC_CLASS = "d-block fontSubDec mb-0"

RTT_SOURCES = {
    "asian_commentary":    ("https://www.rttnews.com/list/asian-commentary.aspx",      4 , DEFAULT_DESC_CLASS),
    "european_commentary": ("https://www.rttnews.com/list/european-commentary.aspx",   4 , DEFAULT_DESC_CLASS),
    "us_commentary":       ("https://www.rttnews.com/list/us-commentary.aspx",         2 , DEFAULT_DESC_CLASS),
    "us_treasury_markets": ("https://www.rttnews.com/list/us-treasury-markets.aspx",   2 , DEFAULT_DESC_CLASS),
    "indian_commentary":   ("https://www.rttnews.com/list/indian-commentary.aspx",     2 , DEFAULT_DESC_CLASS),
    "forex_commentary":    ("https://www.rttnews.com/list/forex-commentary.aspx",      2 , DEFAULT_DESC_CLASS),
    "canadian_commentary": ("https://www.rttnews.com/list/canadian-commentary.aspx",   2 , DEFAULT_DESC_CLASS),
    "commodities":         ("https://www.rttnews.com/list/commodities.aspx",           4 , DEFAULT_DESC_CLASS),
    "market_analysis":     ("https://www.rttnews.com/content/marketanalysis.aspx",     1 , "d-block fontMainDec mt-3")
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}


# ─────────────────────────────────────────────
#  CORE: Single generic scraper
# ─────────────────────────────────────────────
def scrape_rtt(url: str, pages: int = 1, desc_class: str = DEFAULT_DESC_CLASS) -> list[dict]:
    """
    Generic RTTNews scraper.

    Args:
        url   : Base URL of the RTTNews category page.
        pages : Number of pages to scrape (default 1).

    Returns:
        List of dicts with keys: title, timestamp, description.
    """
    all_news = []

    for page in range(1, pages + 1):
        page_url = url if page == 1 else f"{url}?PageNum={page}"

        response = requests.get(page_url, headers=HEADERS, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        for title_tag in soup.find_all("a", class_="fontSubhead fw-semibold text-black"):
            title     = title_tag.get_text(strip=True)
            container = title_tag.parent

            time_tag  = container.find("span", class_="spn-artdate d-block")
            desc_tag  = container.find("p",    class_=desc_class)

            desc_tag = container.find("p", class_=desc_class) \
                       or title_tag.find_next("p", class_=desc_class)
            print(title_tag.prettify())

            all_news.append({
                "title":       title,
                "timestamp":   time_tag.get_text(strip=True) if time_tag else "",
                "description": desc_tag.get_text(strip=True) if desc_tag else "",
            })

    return all_news


# ─────────────────────────────────────────────
#  Convenience wrappers  (drop-in replacements)
#  These keep the same function names your
#  existing code already calls — zero refactor
#  needed elsewhere.
# ─────────────────────────────────────────────
def scrape_asian_commentary()    -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["asian_commentary"]
    return scrape_rtt(url, pages, desc_class)

def scrape_european_commentary() -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["european_commentary"]
    return scrape_rtt(url, pages, desc_class)

def scrape_us_commentary()       -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["us_commentary"]
    return scrape_rtt(url, pages, desc_class)

def scrape_us_treasury_markets() -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["us_treasury_markets"]
    return scrape_rtt(url, pages, desc_class)

def scrape_indian_commentary()   -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["indian_commentary"]
    return scrape_rtt(url, pages, desc_class)

def scrape_forex_commentary()    -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["forex_commentary"]
    return scrape_rtt(url, pages, desc_class)

def scrape_canadian_commentary() -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["canadian_commentary"]
    return scrape_rtt(url, pages, desc_class)

def scrape_commodities()         -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["commodities"]
    return scrape_rtt(url, pages, desc_class)

def scrape_market_analysis()     -> list[dict]:
    url, pages, desc_class = RTT_SOURCES["market_analysis"]
    return scrape_rtt(url, pages, desc_class)


#  scrape ALL sources at once

# def scrape_all() -> dict[str, list[dict]]:
#     """
#     Scrapes every registered RTTNews source.
#
#     Returns:
#         Dict keyed by source name → list of articles.
#     """
#     return {
#         name: scrape_rtt(url, pages)
#         for name, (url, pages) in RTT_SOURCES.items()
#     }





















































































































# ─────────────────────────────────────────────
#  Quick test
# ─────────────────────────────────────────────
# if __name__ == "__main__":
#     results = scrape_market_analysis()
#     for item in results[:3]:
#         print(item["title"])
#         print(item["timestamp"])
#         print(item["description"])
#         print("-" * 60)