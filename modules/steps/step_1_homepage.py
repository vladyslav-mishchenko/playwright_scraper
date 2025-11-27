from utils.pause import human_pause
from playwright.sync_api import Page


def load_homepage(page: Page, url: str) -> None:
    human_pause(page, 5000, 8000, "step 1")
    page.goto(url)
