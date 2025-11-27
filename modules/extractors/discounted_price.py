from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_discounted_price(page: Page, container: ElementHandle) -> Optional[str]:
    element_xpath = (
        "xpath=("
        "//*[contains(@class,'main-price-block')]"
        "//*[contains(@class,'br-pr-op')]"
        ")"
    )

    element = container.query_selector(element_xpath)
    if element:
        return element.inner_text().strip()

    return None
