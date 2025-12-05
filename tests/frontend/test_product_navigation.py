import pytest
from pages.homepage import HomePage
from utils.element_finder import find_first

DETAIL_TITLE_SELECTORS = [
    "h2.name",
    ".product-name",
    ".product-title",
    "h1",
]

@pytest.mark.ui
def test_product_navigation(driver):
    home = HomePage(driver)
    home.load()

    expected_name = home.click_first_product()

    actual_element = find_first(driver, DETAIL_TITLE_SELECTORS)
    actual_name = actual_element.text.strip()

    assert expected_name.lower() in actual_name.lower()
