from playwright.sync_api import sync_playwright
import json
import os


class BrowserAgent:

    def __init__(self):
        self.results = {}

    def save_results(self):
        os.makedirs("output", exist_ok=True)

        with open("output/results.json", "w") as file:
            json.dump(self.results, file, indent=4)

    def take_screenshot(self, page, name):
        os.makedirs("screenshots", exist_ok=True)
        page.screenshot(path=f"screenshots/{name}.png")

    def search_google(self, page):

        print("Opening Google...")

        page.goto("https://www.google.com")

        page.fill('textarea[name="q"]', "Wireless Mouse")

        page.keyboard.press("Enter")

        page.wait_for_timeout(3000)

        self.take_screenshot(page, "google_search")

        print("Google Search Completed.")

    def amazon(self, page):

        print("Opening Amazon...")

        page.goto("https://www.amazon.in")

        page.fill("#twotabsearchtextbox", "Wireless Mouse")

        page.keyboard.press("Enter")

        page.wait_for_timeout(5000)

        self.take_screenshot(page, "amazon")

        try:
            title = page.locator("h2 span").first.inner_text()
            self.results["Amazon Product"] = title
        except:
            self.results["Amazon Product"] = "Not Found"

        print("Amazon Done.")

    def flipkart(self, page):

        print("Opening Flipkart...")

        page.goto("https://www.flipkart.com")

        page.wait_for_timeout(3000)

        try:
            page.locator("input[name='q']").fill("Wireless Mouse")
            page.keyboard.press("Enter")
            page.wait_for_timeout(5000)

            self.take_screenshot(page, "flipkart")

            title = page.locator("div.KzDlHZ").first.inner_text()

            self.results["Flipkart Product"] = title

        except:

            self.results["Flipkart Product"] = "Not Found"

        print("Flipkart Done.")

    def run(self):

        with sync_playwright() as p:

            browser = p.chromium.launch(headless=False)

            page = browser.new_page()

            self.search_google(page)

            self.amazon(page)

            self.flipkart(page)

            self.save_results()

            browser.close()

            print("\nFinished Successfully!")