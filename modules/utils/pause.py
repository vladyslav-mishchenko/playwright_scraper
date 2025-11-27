import random
from playwright.sync_api import Page


def human_pause(page: Page, min: int, max: int, message: str) -> None:
    pause_time = random.randint(min, max)
    page.wait_for_timeout(pause_time)
    print(f"Pause {message} time: {pause_time} ms")
