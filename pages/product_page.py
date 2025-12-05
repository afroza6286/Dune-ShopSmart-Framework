import time
from utils.element_finder import find_first
from utils.universal_locators import ADD_TO_CART_BUTTON_SELECTORS

class ProductPage:
    def __init__(self, driver):
        self.driver = driver

    def add_to_cart(self):
        btn = find_first(self.driver, ADD_TO_CART_BUTTON_SELECTORS)
        btn.click()
        time.sleep(1)

        try:
            alert = self.driver.switch_to.alert
            alert.accept()
        except:
            pass
