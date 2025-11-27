from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_characteristics(page: Page, container: ElementHandle) -> Optional[dict]:
    characteristics = {}

    items = container.query_selector_all("xpath=//div[@class='br-pr-chr-item']")

    for item in items:
        category = item.query_selector("xpath=.//h3")
        category_title = category.inner_text().strip()

        characteristic = {}

        rows = category.query_selector_all("xpath=.//following-sibling::div/div")
        for row in rows:
            title = row.query_selector("xpath=(.//span)[1]").inner_text().strip()
            value = row.query_selector("xpath=(.//span)[2]").inner_text().strip()
            characteristic[title] = value

        characteristics[category_title] = characteristic

    if not characteristics:
        characteristics = None

    return characteristics
