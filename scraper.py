import asyncio
import sys
from playwright.sync_api import sync_playwright

# ✅ Windows fix (IMPORTANT)
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())


def scrape_data(link):
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(link, timeout=60000)
        page.wait_for_timeout(5000)

        # ✅ Scroll to load more results
        for _ in range(30):
            page.mouse.wheel(0, 10000)
            page.wait_for_timeout(2000)

        listings = page.query_selector_all(".Nv2PK")

        for item in listings[:15]:  # limit for stability
            try:
                item.click()
                page.wait_for_timeout(3000)
            except:
                continue

            # --- Extract data ---
            try:
                name = page.query_selector("h1").inner_text()
            except:
                name = "N/A"

            try:
                rating = page.query_selector(".MW4etd").inner_text()
            except:
                rating = "N/A"

            try:
                address = page.query_selector('button[data-item-id="address"]').inner_text()
            except:
                address = "N/A"

            try:
                website = page.query_selector('a[data-item-id="authority"]').get_attribute("href")
            except:
                website = "N/A"

            try:
                phone = page.query_selector('button[data-item-id^="phone"]').inner_text()
            except:
                phone = "N/A"

            results.append({
                "Name": name,
                "Rating": rating,
                "Address": address,
                "Website": website if website else "N/A",
                "Phone": phone
            })

        browser.close()

    return results