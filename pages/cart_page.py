import time
from utils.element_finder import find_first
from utils.universal_locators import CART_LINK_SELECTORS, CART_TABLE_SELECTORS

class CartPage:
    def __init__(self, driver):
        self.driver = driver

    def load(self):
        link = find_first(self.driver, CART_LINK_SELECTORS)
        link.click()
        time.sleep(1)

    def contents(self):
        table = find_first(self.driver, CART_TABLE_SELECTORS)
        return table.text.lower()
