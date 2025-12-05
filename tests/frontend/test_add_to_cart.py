import pytest
from pages.homepage import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

@pytest.mark.ui
def test_add_to_cart(driver):
    home = HomePage(driver)
    home.load()

    name = home.click_first_product()

    product = ProductPage(driver)
    product.add_to_cart()

    cart = CartPage(driver)
    cart.load()

    assert name.lower() in cart.contents()
