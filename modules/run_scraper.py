from playwright.sync_api import sync_playwright

from steps.step_1_homepage import load_homepage
from steps.step_2_input_search import fill_search_form
from steps.step_3_submit_search import click_search_button
from steps.step_4_search_result import open_search_result
from steps.step_5_parsing import parsing_data


def main():
    with sync_playwright() as p:

        # custom viewport
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={"width": 1377, "height": 683})

        # window size
        # browser = p.chromium.launch(headless=False)
        # context = browser.new_context(viewport=None)

        page = context.new_page()

        # step 1: homepage
        url = "https://brain.com.ua"
        load_homepage(page, url)

        # step 2: search form
        text = "Apple iPhone 15 128GB Black"
        fill_search_form(page, text)

        # step 3: submit search
        click_search_button(page)

        # step 4: open search result
        open_search_result(page)

        # step 5: parsing data
        data = parsing_data(page)
        print(data)

        input("Press Enter to close the browser...")
        browser.close()


if __name__ == "__main__":
    main()
