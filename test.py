# import requests
# from bs4 import BeautifulSoup
# from datetime import datetime
#
# def check_site():
#     url = "https://www.rttnews.com/"
#     headers = {"User-Agent": "Mozilla/5.0 Chrome/120.0.0.0"}
#
#     try:
#         res = requests.get(url, headers=headers, timeout=10)
#     except requests.RequestException as e:
#         print(f"DEAD — could not reach site: {e}")
#         return
#
#     # check 1: basic connectivity
#     print(f"Status code   : {res.status_code}")
#     if res.status_code != 200:
#         print("DEAD — non-200 response")
#         return
#
#     # check 2: response time
#     elapsed = res.elapsed.total_seconds()
#     print(f"Response time : {elapsed:.2f}s")
#     if elapsed > 10:
#         print("WARNING — site is very slow")
#
#     # check 3: page has actual content
#     soup = BeautifulSoup(res.text, "lxml")
#     articles = soup.find_all("a", href=True)
#     print(f"Links found   : {len(articles)}")
#     if len(articles) < 10:
#         print("WARNING — very few links, page may not have loaded correctly")
#
#     # check 4: look for a recent date on the page
#     # if the newest article is older than 24 hours on a weekday, something is off
#     time_tags = soup.find_all("time")
#     if time_tags:
#         print(f"Date tags found : {len(time_tags)}")
#         print(f"Latest datetime : {time_tags[0].get('datetime') or time_tags[0].get_text()}")
#     else:
#         print("No <time> tags found — date check skipped")
#
#     print("\nSite is LIVE and responding correctly.")
#
# check_site()


import requests
from bs4 import BeautifulSoup

url = "https://www.rttnews.com"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"
}

response = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify())
# quit()

a_tag = soup.find("a", class_="no-underline text-black")
link = a_tag["href"]
print(link)

h5_tag = soup.find('h5', class_="fontSubhead fw-semibold text-black")
title = h5_tag.get_text(strip=True)
print(title)





print("Status code:", response.status_code)   # 200 means success
# print("Total HTML length:", len(response.text))  # how many characters came back

# with open("rttnews_raw.html", "w", encoding="utf-8") as f:
#     f.write(response.text)
#
# print("Saved. Open rttnews_raw.html in your browser.")

