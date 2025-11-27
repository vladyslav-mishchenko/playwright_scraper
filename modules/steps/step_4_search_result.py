from utils.pause import human_pause
from playwright.sync_api import Page


def open_search_result(page: Page) -> None:
    element_xpath = (
        "xpath=(//*[contains(@class,'tab-content')]"
        "//*[contains(@class,'view-grid')]"
        "//*[contains(@class,'product-wrapper')]"
        "//*[contains(@class,'br-pp-desc')]"
        "//a)[1]"
    )

    page.wait_for_selector(element_xpath)
    human_pause(page, 10000, 17000, "step 4")
    page.click(element_xpath)
