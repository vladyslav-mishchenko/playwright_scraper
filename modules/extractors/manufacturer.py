from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_manufacturer(page: Page, container: ElementHandle) -> Optional[str]:
    element_xpath = (
        "xpath=("
        "//div[@class='br-pr-chr-item'][.//h3[text()='Інші']]"
        "//div/div[span[1][text()='Виробник']]/span[2]"
        ")"
    )

    element = container.query_selector(element_xpath)
    if element:
        return element.inner_text().strip()

    return None
