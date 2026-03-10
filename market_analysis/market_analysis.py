import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.rttnews.com"
URL = "https://www.rttnews.com/content/marketanalysis.aspx"

headers = {
    # Pretend to be a real browser, otherwise the site may block you
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

# response = requests.get(URL, headers=headers)
# soup = BeautifulSoup(response.text, "lxml")
# # print(soup.prettify())
#
# title = soup.find("a", class_= "fontSubhead fw-semibold text-black")
# print("title: ", title.get_text(strip=True))
#
# time = soup.find("span", class_ = "spn-artdate d-block")
# print("time: ", time.get_text(strip=True))

# description = soup.find("p", class_ = "d-block fontMainDec mt-3")
# print("description: ", description.get_text(strip=True))

import requests
from bs4 import BeautifulSoup
from fastapi import APIRouter

router = APIRouter()

URL = "https://www.rttnews.com/content/marketanalysis.aspx"

headers = {
    "User-Agent": "Mozilla/5.0"
}

def scrape_market_analysis():

    response = requests.get(URL, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    all_news = []

    titles = soup.find_all("a", class_="fontSubhead fw-semibold text-black")
    times = soup.find_all("span", class_="spn-artdate d-block")
    descriptions = soup.find_all("p", class_="d-block fontMainDec mt-3")

    for title, time, desc in zip(titles, times, descriptions):

        news = {
            "title": title.text.strip(),
            "time": time.text.strip(),
            "description": desc.text.strip()
        }

        all_news.append(news)

    return all_news


