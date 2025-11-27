from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_internal_memory(page: Page, container: ElementHandle) -> Optional[str]:
    element_xpath = (
        "xpath=("
        "//div[@class='br-pr-chr-item'][.//h3[text()=\"Функції пам'яті\"]]"
        '//div/div[span[1][text()="Вбудована пам\'ять"]]/span[2]'
        ")"
    )

    element = container.query_selector(element_xpath)
    if element:
        return element.inner_text().strip()

    return None
