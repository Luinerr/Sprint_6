from selenium import webdriver
from selenium.webdriver.firefox.options import Options
import pytest

from src.constants import BASE_URL


@pytest.fixture()
def driver():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--window-size=1440,900')
    driver = webdriver.Firefox(options)
    yield driver
    driver.quit()

@pytest.fixture(autouse=True)
def open_main_page(driver):
    driver.get(BASE_URL)