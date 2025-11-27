from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_name(page: Page, container: ElementHandle) -> Optional[str]:
    element_xpath = (
        "xpath=("
        "//*[contains(@class,'main-right-block')]"
        "//*[contains(@class,'desktop-only-title')]"
        ")"
    )

    element = container.query_selector(element_xpath)
    if element:
        return element.inner_text().strip()

    return None
