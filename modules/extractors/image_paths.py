from typing import Optional
from playwright.sync_api import Page, ElementHandle


def extract_image_paths(page: Page, container: ElementHandle) -> Optional[list]:
    element_xpath = (
        "xpath=(" "//div[@class='slick-track']" "//img[@class='br-main-img']" ")"
    )

    image_paths = []

    images = container.query_selector_all(element_xpath)
    image_urls = [img.get_attribute("src") for img in images]

    for url in image_urls:
        image_paths.append(url)

    if not image_paths:
        return None

    return image_paths
