from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_reviews(page: Page, container: ElementHandle) -> Optional[str]:
    element_xpath = (
        "xpath=("
        "//*[@id='br-pr-1']"
        "//*[contains(@class, 'main-comments-block')]"
        "//a[contains(@class, 'reviews-count')]"
        ")"
    )

    element = container.query_selector(element_xpath)
    if element:
        return element.inner_text().strip()

    return None
