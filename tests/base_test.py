import pytest
from pages.login_page import LoginPage
from pages.search_page import SearchPage


@pytest.mark.usefixtures("setup_driver")
class BaseTest:
    login_page: LoginPage
    search_page: SearchPage
