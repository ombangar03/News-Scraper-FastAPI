# import requests
# from bs4 import BeautifulSoup
# from fastapi import APIRouter
#
# base_url = "https://www.rttnews.com/list/forex-commentary.aspx"
#
# headers = {
#     # Pretend to be a real browser, otherwise the site may block you
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
# }
#
#
# response = requests.get(base_url, headers=headers)
# soup = BeautifulSoup(response.text, "html.parser")
# print(soup.prettify())

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.rttnews.com"
URL = "https://www.rttnews.com/list/forex-commentary.aspx"

headers = {
    "User-Agent": "Mozilla/5.0"
}

def scrape_forex_commentary():

    all_news = []

    for page in range(1, 3):

        if page == 1:
            url = URL
        else:
            url = f"{URL}?PageNum={page}"

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        titles = soup.find_all("a", class_="fontSubhead fw-semibold text-black")

        for title_tag in titles:

            title = title_tag.get_text(strip=True)

            container = title_tag.parent

            time_tag = container.find("span", class_="spn-artdate d-block")
            desc_tag = container.find("p", class_="d-block fontSubDec mb-0")

            timestamp = time_tag.get_text(strip=True) if time_tag else ""
            description = desc_tag.get_text(strip=True) if desc_tag else ""

            all_news.append({
                "title": title,
                "timestamp": timestamp,
                "description": description
            })

    return all_news