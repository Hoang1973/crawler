import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0"}

BASE_URL = "https://dantri.com.vn/phap-luat.htm"
#https://vnexpress.net/phap-luat
#https://tuoitre.vn/phap-luat.htm
def get_article_links():
    res = requests.get(BASE_URL, headers=HEADERS)
    soup = BeautifulSoup(res.text, "html.parser")

    links = []

    for a in soup.find_all("a", href=True):
        href = a["href"]

        # lọc link bài báo thật
        if href.startswith("https://dantri.com.vn/") and "-" in href:
            links.append(href)

    return list(set(links))


def crawl_article(url):
    res = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(res.text, "html.parser")

    title = soup.find("h1")
    title = title.text if title else ""

    paragraphs = soup.find_all("p")
    content = " ".join([p.text for p in paragraphs])

    return {
        "url": url,
        "title": title,
        "content": content
    }