import pytest
from pages.homepage import HomePage

@pytest.mark.ui
def test_homepage_loads(driver):
    home = HomePage(driver)
    home.load()

    grid = home.product_grid()
    assert grid.is_displayed()
