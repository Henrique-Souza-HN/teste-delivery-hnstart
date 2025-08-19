from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time
import os
import requests

class SeleniumFoodScraper:
    def __init__(self, base_url="https://pt.pngtree.com/free-vectors/food"):
        self.base_url = base_url
        self.driver = None
        self.images = []
        self.output_dir = "images"

    def setup_driver(self):
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        service = Service()  # Assumes chromedriver is in PATH
        self.driver = webdriver.Chrome(service=service, options=options)

    def scroll_page(self, scrolls=5, pause=2):
        for _ in range(scrolls):
            self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
            time.sleep(pause)

    def scrape_images(self):
        self.setup_driver()
        self.driver.get(self.base_url)
        time.sleep(3)
        self.scroll_page(scrolls=10, pause=2)

        selectors = ["div.item", "div.img-box", "div.element-item"]
        total_found = 0
        for selector in selectors:
            items = self.driver.find_elements(By.CSS_SELECTOR, selector)
            print(f"Found {len(items)} items with selector '{selector}'")
            total_found += len(items)
            for idx, item in enumerate(items):
                try:
                    img_elem = item.find_element(By.TAG_NAME, "img")
                    img_url = img_elem.get_attribute("src")
                    title_elem = item.find_element(By.CSS_SELECTOR, "h3.title, h4.title, a.title")
                    title = title_elem.text.strip() if title_elem else "food_image"
                    print(f"Item {idx+1} ({selector}): title='{title}', img_url='{img_url}'")
                    if img_url and title:
                        self.images.append({"title": title, "url": img_url})
                except Exception as e:
                    print(f"Error processing item {idx+1} ({selector}): {e}")
                    continue
        print(f"Total items found: {total_found}")

        self.driver.quit()

    def download_images(self):
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

        for i, img in enumerate(self.images):
            try:
                response = requests.get(img["url"], stream=True)
                response.raise_for_status()
                ext = os.path.splitext(img["url"].split("?")[0])[1] or ".jpg"
                filename = f"{i+1:03d}_{img['title'].replace(' ', '_').replace('/', '_')}{ext}"
                filepath = os.path.join(self.output_dir, filename)
                with open(filepath, "wb") as f:
                    for chunk in response.iter_content(1024):
                        f.write(chunk)
                print(f"Downloaded {filename}")
            except Exception as e:
                print(f"Failed to download {img['title']}: {e}")

def main():
    scraper = SeleniumFoodScraper()
    scraper.scrape_images()
    scraper.download_images()

if __name__ == "__main__":
    main()
