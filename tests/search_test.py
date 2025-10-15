import time
from faulthandler import is_enabled

import allure
from selenium.webdriver.common.by import By
from tests.base_test import BaseTest
from pages.search_page import SearchPage
from pages.locators import Locators


class TestSearch(BaseTest):
    SEARCH_BUTTON = (By.CSS_SELECTOR, "[data-test='LandingSearchButton']")
    CURRENCY_AREA = (By.CSS_SELECTOR, "[data-test='TopNav-RegionalSettingsButton']")
    CURRENCY_BTN = (By.CSS_SELECTOR, "#tab-1")
    DEPARTURE_DATE=(By.CSS_SELECTOR,"[data-value='2025-09-26']")

    @allure.title("חיפוש תקני")
    @allure.description("בודק שהחיפוש מתבצע בהצלחה כאשר מוזנים מוצא, יעד ותאריכים")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_book_flights(self):
        self.login_page.coockies_reject()
        self.search_page.book_flight("Tel Aviv", "London")
        self.search_page.select_dates("2025-11-01", "2025-12-30")
        self.search_page.click_search_btn()
        url = self.driver.current_url
        assert "search" in url

    @allure.title("שינוי מטבע")
    @allure.description("בודק שמחיר המטבע השתנה")
    @allure.severity(allure.severity_level.NORMAL)
    def test_change_currency(self):
        self.login_page.coockies_reject()
        self.search_page.change_currency()
        msg = self.driver.find_element(*Locators.CURRENCY_TEXT ).text
        assert msg == "AUD"

    @allure.title(" שינוי מדינה ושפה ")
    @allure.description("בודק שהחלפת אזור המדינה לשפה צרפתית פועלת")
    @allure.severity(allure.severity_level.NORMAL)
    def test_change_region_country(self):
        self.login_page.coockies_reject()
        language = self.search_page.region_country()
        assert language == "Español"

    @allure.title("חיפוש טיסה בכיוון אחד בלבד")
    @allure.description("בודק חיפוש טיסה One Way ומעבר לעמוד תוצאות")
    @allure.severity(allure.severity_level.NORMAL)
    def test_book_flights_one_way(self):
        self.login_page.coockies_reject()
        self.search_page.book_flight("Tel Aviv", "London")
        self.search_page.one_way_ticket()
        self.search_page.click_search_btn()
        url = self.driver.current_url
        assert "search" in url


    @allure.title("  הוספת נוסע נוסף")
    @allure.description("בודק שהוספת נוסע בשדה הנוסעים מעלה את המספר ל-2")
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_passenger(self):
        self.login_page.coockies_reject()
        num = self.search_page.add_passenger()
        assert num == "2"


    @allure.title("חיפוש ללא שדה מוצא")
    @allure.description("בודק שכפתור החיפוש לא פעיל כאשר לא הוזן מוצא")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_without_origin(self):
        self.login_page.coockies_reject()
        time.sleep(1)
        self.search_page.enter_destination("London")
        time.sleep(1)
        is_enabled = self.driver.find_element(*Locators.SEARCH_BUTTON).is_enabled()
        assert not is_enabled

    @allure.title("מחיר הטיסה הראשונה מעל 100₪")
    @allure.description("בודק שכאשר נלחץ על Cheapest הטיסה הראשונה באמת מעל 100₪")
    @allure.severity(allure.severity_level.NORMAL)
    def test_price_above(self):
        self.login_page.coockies_reject()
        self.search_page.book_flight("Tel Aviv", "London")
        self.search_page.select_dates("2025-11-01", "2025-12-30")
        self.search_page.click_search_btn()
        time.sleep(5)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        cheapest_btn = self.driver.find_element(*Locators.SORT_BY_CHEAPEST)
        cheapest_btn.click()
        time.sleep(10)
        price_text = self.driver.find_element(*Locators.RESULT_CARD_PRICE ).text
        price_number = int(''.join(filter(str.isdigit, price_text)))
        assert price_number > 100




