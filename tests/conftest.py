import pytest
from selenium import webdriver

from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.locators import Locators


@pytest.fixture(scope="function", autouse=True)
def setup_driver(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.kiwi.com/en/?destination=-&origin=-")

    request.cls.driver = driver
    request.cls.login_page = LoginPage(driver)
    request.cls.search_page = SearchPage(driver)
    request.cls.locators = Locators()







    yield
    driver.quit()
