from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_display_resolution(page: Page, container: ElementHandle) -> Optional[str]:
    element_xpath = (
        "xpath=("
        "//div[@class='br-pr-chr-item'][.//h3[text()='Дисплей']]"
        "//div/div[span[1][text()='Роздільна здатність екрану']]/span[2]"
        ")"
    )

    element = container.query_selector(element_xpath)
    if element:
        return element.inner_text().strip()

    return None
