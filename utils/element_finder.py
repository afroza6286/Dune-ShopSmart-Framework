from selenium.common.exceptions import NoSuchElementException

def find_first(driver, selectors, by="css selector"):
    for selector in selectors:
        try:
            return driver.find_element(by, selector)
        except NoSuchElementException:
            continue
    raise NoSuchElementException(f"No valid selector found from: {selectors}")
