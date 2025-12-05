import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils.api_client import APIClient

 
@pytest.fixture 
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

@pytest.fixture
def api_client():
    return APIClient("MOCK API :)")  

@pytest.fixture
def test_product_data():
    return {"id": 1}