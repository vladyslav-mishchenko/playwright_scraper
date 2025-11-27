from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_product_code(page: Page, container: ElementHandle) -> Optional[str]:
    element_xpath = (
        "xpath=(" "//div[@id='br-pr-1']" "//*[contains(@class, 'br-pr-code-val')]" ")"
    )

    element = container.query_selector(element_xpath)
    if element:
        return element.inner_text().strip()

    return None
