from utils.pause import human_pause
from playwright.sync_api import Page


def click_search_button(page: Page) -> None:
    element_xpath = (
        "xpath=(//*[contains(@class,'header-bottom')]"
        "//*[contains(@class,'header-bottom-in')]"
        "//*[contains(@class,'qsr-submit')])"
    )

    page.wait_for_selector(element_xpath)
    human_pause(page, 7000, 12000, "step 3")
    page.click(element_xpath)
