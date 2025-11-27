from utils.pause import human_pause
from playwright.sync_api import Page


def fill_search_form(page: Page, query: str) -> None:
    element_xpath = (
        "xpath=(//*[contains(@class,'header-bottom')]"
        "//*[contains(@class,'header-bottom-in')]"
        "//*[contains(@class,'quick-search-input')])"
    )

    page.wait_for_selector(element_xpath)
    human_pause(page, 15000, 20000, "step 2")
    page.type(element_xpath, query, delay=100)
