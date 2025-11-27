from utils.pause import human_pause
from playwright.sync_api import Page

from extractors.name import extract_name
from extractors.price import extract_price
from extractors.discounted_price import extract_discounted_price
from extractors.reviews import extract_reviews
from extractors.image_paths import extract_image_paths
from extractors.product_code import extract_product_code
from extractors.characteristics import extract_characteristics
from extractors.color import extract_color
from extractors.internal_memory import extract_internal_memory
from extractors.screen_diagonal import extract_screen_diagonal
from extractors.display_resolution import extract_display_resolution
from extractors.manufacturer import extract_manufacturer
from extractors.series import extract_series


def parsing_data(page: Page) -> dict:
    data = {}

    product_container_xpath = "//*[contains(@class, 'br-pr-chr')]"
    characteristics_container_xpath = "//*[contains(@class, 'br-body-product')]"

    product_container = page.wait_for_selector(product_container_xpath)
    characteristics_container = page.wait_for_selector(characteristics_container_xpath)

    human_pause(page, 5000, 10000, "step 5")

    data["name"] = extract_name(page, product_container)
    data["price"] = extract_price(page, product_container)
    data["discounted_price"] = extract_discounted_price(page, product_container)
    data["reviews"] = extract_reviews(page, product_container)
    data["image_paths"] = extract_image_paths(page, product_container)
    data["product_code"] = extract_product_code(page, product_container)
    data["characteristics"] = extract_characteristics(page, characteristics_container)
    data["color"] = extract_color(page, characteristics_container)
    data["internal_memory"] = extract_internal_memory(page, characteristics_container)
    data["screen_diagonal"] = extract_screen_diagonal(page, characteristics_container)
    data["display_resolution"] = extract_display_resolution(
        page, characteristics_container
    )
    data["manufacturer"] = extract_manufacturer(page, characteristics_container)
    data["series"] = extract_series(page, characteristics_container)

    return data
