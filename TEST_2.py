# import requests
# from bs4 import BeautifulSoup
#
# URL = "https://www.rttnews.com/"
#
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                   "AppleWebKit/537.36 (KHTML, like Gecko) "
#                   "Chrome/120.0.0.0 Safari/537.36"
# }
#
# response = requests.get(URL, headers=headers)
#
# if response.status_code == 200:
#     print("Page fetched successfully!")
# else:
#     print(f"Failed: Status code {response.status_code}")
#
# soup = BeautifulSoup(response.text, "lxml")
#
# # Let's see the page title first
# # with open("rtt_news_html.txt", "w", encoding="utf-8") as f:
# #     f.write(soup.prettify())
#
# articles = []
#
# # Find all news items (adjust selector after inspecting the site)
# news_items = soup.find_all("div", class_="news_item")  # ← inspect & confirm this class
#
# for item in news_items:
#     headline_tag = item.find("a")
#
#     if headline_tag:
#         title = headline_tag.get_text(strip=True)
#         link = headline_tag["href"]
#
#         # Make relative URLs absolute
#         if link.startswith("/"):
#             link = "https://www.rttnews.com" + link
#
#         articles.append({
#             "title": title,
#             "link": link
#         })
#
# # Print results
# for article in articles:
#     print(f" {article['title']}")
#     print(f" {article['link']}\n")

import requests
from bs4 import BeautifulSoup
import json
import csv
import time
import re
from datetime import datetime

BASE_URL  = "https://www.rttnews.com"
HOME_URL  = "https://www.rttnews.com/content/newsstories.aspx"
MAX_ARTICLES = 10
DELAY = 1.5

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36",
    "Accept":          "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Referer":         "https://www.rttnews.com/",
}


def fetch(url):
    try:
        res = requests.get(url, headers=HEADERS, timeout=15)
        print(f"  [{res.status_code}] {url}")
        if res.status_code == 200:
            return BeautifulSoup(res.text, "lxml")
        print(f"  Non-200 status: {res.status_code}")
        return None
    except requests.RequestException as e:
        print(f"  Request error: {e}")
        return None


def clean(text):
    return re.sub(r'\s+', ' ', text).strip() if text else ""


# -----------------------------------------------------------------------
# HOMEPAGE SCRAPING
# RTTNews lists articles on their news page as <div class="news_item">
# or similar wrappers. Each item has an <a> tag with the headline and link.
# We also look for a date/time span and a short description near the link.
# -----------------------------------------------------------------------

def get_article_links():
    print("Scraping homepage for article links...")
    soup = fetch(HOME_URL)

    if not soup:
        # fallback to main homepage
        print("Trying main homepage as fallback...")
        soup = fetch(BASE_URL)

    if not soup:
        print("Could not reach RTTNews. Check your internet connection.")
        return []

    # save raw HTML so you can open it in a browser and inspect the structure
    with open("rttnews_debug.html", "w", encoding="utf-8") as f:
        f.write(soup.prettify())
    print("  Raw HTML saved to rttnews_debug.html for inspection")

    seen   = set()
    links  = []

    # RTTNews article URLs follow the pattern:
    # /3/YYYY/article-slug-NNNNNN.aspx  or  /YYYY/article-slug.aspx
    # We grab every <a> tag whose href matches this pattern.
    for a in soup.find_all("a", href=True):
        href  = a["href"]
        title = clean(a.get_text())

        # skip nav links, ads, short anchor text
        if len(title) < 15:
            continue

        # must look like an article URL
        if not re.search(r'/20\d{2}/', href) and ".aspx" not in href:
            continue

        if href in seen:
            continue
        seen.add(href)

        full_url = href if href.startswith("http") else BASE_URL + href

        # try to grab a timestamp near this link
        parent    = a.find_parent(["li", "div", "td", "article"])
        timestamp = "N/A"
        if parent:
            time_tag = (
                parent.find("time") or
                parent.find(class_=re.compile(r"date|time|stamp|published", re.I)) or
                parent.find("span", class_=re.compile(r"date|time", re.I))
            )
            if time_tag:
                timestamp = clean(time_tag.get("datetime") or time_tag.get_text())

        # try to grab a short description/teaser near this link
        description = "N/A"
        if parent:
            desc_tag = parent.find("p")
            if desc_tag:
                description = clean(desc_tag.get_text())

        links.append({
            "title":       title,
            "link":        full_url,
            "description": description,
            "timestamp":   timestamp,
        })

    print(f"  Found {len(links)} article links")
    return links[:MAX_ARTICLES]


# -----------------------------------------------------------------------
# ARTICLE PAGE SCRAPING
# RTTNews wraps the full article text inside <div id="rttstory">.
# This is a consistent, semantic ID used across all article pages.
# We strip scripts/ads inside it before extracting text.
# -----------------------------------------------------------------------

def scrape_article(article):
    soup = fetch(article["link"])
    if not soup:
        article["body"] = "N/A"
        return article

    # grab body
    body_tag = (
        soup.find("div", id="rttstory") or
        soup.find("div", class_=re.compile(r"article.?body|story.?content|articletext", re.I)) or
        soup.find("article")
    )

    if body_tag:
        for tag in body_tag(["script", "style", "ins", "iframe", "noscript", "figure"]):
            tag.decompose()
        article["body"] = clean(body_tag.get_text())
    else:
        article["body"] = "N/A"

    # if homepage didn't give us a timestamp, try the article page itself
    if article["timestamp"] == "N/A":
        time_tag = (
            soup.find("time") or
            soup.find(class_=re.compile(r"date|time|publish|posted", re.I))
        )
        if time_tag:
            article["timestamp"] = clean(time_tag.get("datetime") or time_tag.get_text())

    # same for description — fall back to meta description tag
    if article["description"] == "N/A":
        meta = soup.find("meta", attrs={"name": "description"})
        if meta and meta.get("content"):
            article["description"] = clean(meta["content"])

    print(f"  title       : {article['title'][:65]}")
    print(f"  timestamp   : {article['timestamp']}")
    print(f"  description : {article['description'][:80]}")
    print(f"  body chars  : {len(article['body'])}")

    return article


# -----------------------------------------------------------------------
# SAVE
# -----------------------------------------------------------------------

def save(articles):
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")

    json_path = f"rttnews_{ts}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(articles, f, indent=4, ensure_ascii=False)
    print(f"Saved JSON -> {json_path}")

    csv_path = f"rttnews_{ts}.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=articles[0].keys())
        writer.writeheader()
        writer.writerows(articles)
    print(f"Saved CSV  -> {csv_path}")


# -----------------------------------------------------------------------
# MAIN
# -----------------------------------------------------------------------

def main():
    print("--- RTTNews Scraper ---\n")
    start = time.time()

    # step 1: collect article links from the homepage
    articles = get_article_links()
    if not articles:
        print("No articles found.")
        print("Open rtt_news_debug.html and look for the <a> tag wrapping a headline.")
        print("Find its parent tag and class, then update get_article_links() accordingly.")
        return

    # step 2: visit each article and extract the full body
    print(f"\nFetching full article content ({len(articles)} articles)...\n")
    for i, article in enumerate(articles, 1):
        print(f"[{i}/{len(articles)}]")
        scrape_article(article)
        print()
        if i < len(articles):
            time.sleep(DELAY)

    # step 3: save
    save(articles)
    print(f"\nDone. {len(articles)} articles scraped in {round(time.time() - start, 1)}s")


if __name__ == "__main__":
    main()