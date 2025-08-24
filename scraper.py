import requests
from bs4 import BeautifulSoup

def scrape_scholarships():
    url = "https://www.findaphd.com/phds/computer-science/?01w0"
    resp = requests.get(url, timeout=15)
    soup = BeautifulSoup(resp.text, "html.parser")

    results = []
    for item in soup.select(".SearchResultItem"):
        title = item.select_one(".SearchResultItem__title")
        if not title:
            continue
        link = "https://www.findaphd.com" + item.select_one("a")["href"]
        inst = item.select_one(".SearchResultInstitution")
        inst_text = inst.get_text(strip=True) if inst else ""
        results.append(f"{title.get_text(strip=True)} | {inst_text} | {link}")

    return results
