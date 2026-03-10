# import requests
# from bs4 import BeautifulSoup
# from datetime import datetime
#
# BASE_URL = "https://www.rttnews.com/list/commodities.aspx"
#
# headers = {
#     # Pretend to be a real browser, otherwise the site may block you
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
# }
#
# response = requests.get(BASE_URL, headers=headers, timeout=10)
# soup = BeautifulSoup(response.text, "html.parser")
# # print(soup.prettify())
# titles = soup.find_all("a", class_="fontSubhead fw-semibold text-black")
#
# # title = soup.find_all("a", class_= "fontSubhead fw-semibold text-black")
# # print("title: ",title.get_text(strip=True))
#
#
# # time = soup.find_all("span", class_ = "spn-artdate d-block")
# # print("timestamp: ",time.get_text(strip=True))
#
# # description = soup.find_all("p", class_ = "d-block fontSubDec mb-0")
# # print("description: ", description.get_text(strip=True))
#
#
# for title_tag in titles:
#
#     title = title_tag.get_text(strip=True)
#
#     container = title_tag.parent
#
#     time_tag = container.find("span", class_="spn-artdate d-block")
#     desc_tag = container.find("p", class_="d-block fontSubDec mb-0")
#
#     if time_tag:
#         timestamp = time_tag.get_text(strip=True)
#     else:
#         timestamp = ""
#
#     if desc_tag:
#         description = desc_tag.get_text(strip=True)
#     else:
#         description = ""
#
#     print("Title:", title)
#     print("Timestamp:", timestamp)
#     print("Description:", description)
#     print("-" * 60)
#

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.rttnews.com/list/commodities.aspx"

headers = {
    "User-Agent": "Mozilla/5.0"
}


def scrape_commodities():

    all_news = []

    for page in range(1, 5):

        if page == 1:
            url = BASE_URL
        else:
            url = f"{BASE_URL}?PageNum={page}"

        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        titles = soup.find_all("a", class_="fontSubhead fw-semibold text-black")

        for title_tag in titles:

            title = title_tag.get_text(strip=True)

            container = title_tag.parent

            time_tag = container.find("span", class_="spn-artdate d-block")
            desc_tag = container.find("p", class_="d-block fontSubDec mb-0")

            if time_tag:
                timestamp = time_tag.get_text(strip=True)
            else:
                timestamp = ""

            if desc_tag:
                description = desc_tag.get_text(strip=True)
            else:
                description = ""

            all_news.append({
                "title": title,
                "timestamp": timestamp,
                "description": description
            })

    return all_news