from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time

BASE_URL = "https://esports.battlegroundsmobileindia.com/"
visited = set()
all_text = []

def is_valid_url(url):
    return urlparse(url).netloc == urlparse(BASE_URL).netloc

def get_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def crawl(driver, url):
    if url in visited:
        return
    if not is_valid_url(url):
        return

    print(f"Crawling: {url}")
    visited.add(url)

    try:
        driver.get(url)
        time.sleep(3)
        soup = BeautifulSoup(driver.page_source, "html.parser")

        page_text = soup.get_text(separator=" ", strip=True)
        all_text.append(page_text)

        links = soup.find_all("a", href=True)
        for link in links:
            next_url = urljoin(BASE_URL, link["href"])
            if is_valid_url(next_url):
                crawl(driver, next_url)

    except:
        return

if __name__ == "__main__":
    driver = get_driver()
    crawl(driver, BASE_URL)
    driver.quit()

    full_text = "\n".join(all_text)

    with open("raw_text.txt", "w", encoding="utf-8") as f:
        f.write(full_text)

    print("Crawling complete.")