import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.rttnews.com"
URL = "https://www.rttnews.com/list/indian-commentary.aspx"

headers = {
    "User-Agent": "Mozilla/5.0"
}


def scrape_indian_commentary():

    all_news = []

    for page in range(1, 3):

        if page == 1:
            url = URL
        else:
            url = f"{URL}?PageNum={page}"

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        title_tags = soup.find_all("a", class_="fontSubhead fw-semibold text-black")

        for title_tag in title_tags:

            title = title_tag.get_text(strip=True)

            container = title_tag.parent

            time_tag = container.find("span", class_="spn-artdate d-block")
            description_tag = container.find("p", class_="d-block fontSubDec mb-0")

            timestamp = time_tag.get_text(strip=True) if time_tag else ""
            description = description_tag.get_text(strip=True) if description_tag else ""

            all_news.append({
                "title": title,
                "timestamp": timestamp,
                "description": description
            })

    return all_news