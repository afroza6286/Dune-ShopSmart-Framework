import time
from utils.element_finder import find_first
from utils.universal_locators import PRODUCT_GRID_SELECTORS, PRODUCT_LINK_SELECTORS
from utils.config import BASE_URL

class HomePage:
    def __init__(self, driver):
        self.driver = driver

    def load(self):
        self.driver.get(BASE_URL)
        time.sleep(1)

    def product_grid(self):
        return find_first(self.driver, PRODUCT_GRID_SELECTORS)

    def click_first_product(self):
        product = find_first(self.driver, PRODUCT_LINK_SELECTORS)
        name = product.text.strip()
        product.click()
        return name
