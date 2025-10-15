import time
from faulthandler import is_enabled

import allure
from selenium.webdriver.common.by import By
from tests.base_test import BaseTest
from pages.locators import Locators


class TestMain(BaseTest):

    @allure.title("בדיקת מקסימום נוסעים")
    @allure.description("בודק שמספר הנוסעים המקסימלי הוא 9")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_max_passenger(self):
        self.login_page.coockies_reject()
        max_passenger = int(self.search_page.max_passengers())
        assert max_passenger == 9

    @allure.title("סינון טיסות ישירות בלבד")
    @allure.description("בודק שהפעלת סינון Direct מציגה טיסות ללא עצירות בלבד")
    @allure.severity(allure.severity_level.NORMAL)
    def test_direct_flight_filter(self):
        self.login_page.coockies_reject()
        self.search_page.book_flight("Tel Aviv", "London")
        self.search_page.select_dates("2025-11-01", "2025-12-30")
        self.search_page.click_search_btn()
        time.sleep(6)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(2)
        self.driver.find_element(*Locators.DIRECT_BTN).click()
        time.sleep(10)
        stops_text = self.driver.find_element(*Locators.STOP_TEXT).text.lower()
        assert "direct" in stops_text, f"❌ הטיסה אינה ישירה: {stops_text}"

    @allure.title("בדיקת הוספה של תיק יד")
    @allure.description("בודק שניתן להוסיף רק תיק יד אחד לנוסע")
    @allure.severity(allure.severity_level.NORMAL)
    def test_max_Cabin_baggage(self):
        self.login_page.coockies_reject()
        self.search_page.book_flight("Tel Aviv", "London")
        self.search_page.select_dates("2025-11-01", "2025-12-30")
        self.search_page.click_search_btn()
        time.sleep(6)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        self.driver.find_element(*Locators.ADD_BAG_BTN).click()
        cabin_num = int(self.driver.find_element(*Locators.CABIN_VALUE).get_attribute("value"))
        time.sleep(3)
        # is_unclick=self.driver.find_element(By.CSS_SELECTOR,"[aria-label='Add cabin bag']").is_enabled()
        assert cabin_num <= 1

    @allure.title("בדיקת ניקוי תיק יד")
    @allure.description("בודק שכפתור Clear מאפס את מספר תיקי היד")
    @allure.severity(allure.severity_level.MINOR)
    def test_clear_cabin_baggage(self):
        self.login_page.coockies_reject()
        self.search_page.book_flight("Tel Aviv", "London")
        self.search_page.select_dates("2025-11-01", "2025-12-30")
        self.search_page.click_search_btn()
        time.sleep(6)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        self.driver.find_element(*Locators.ADD_BAG_BTN).click()
        time.sleep(9)
        buttons = self.driver.find_elements(*Locators.LIST_BUTTON)
        buttons[0].click()
        time.sleep(9)
        after_clear = int(self.driver.find_element(*Locators.CABIN_VALUE).get_attribute("value"))
        time.sleep(3)
        assert after_clear == 0

    @allure.title("בדיקת חיפוש טיסה הכי זול")
    @allure.description("בדיקה שהמחיר הראשון שמופיע הכי זול")
    @allure.severity(allure.severity_level.NORMAL)
    def test_Validate_cheapest_flight(self):
        self.login_page.coockies_reject()
        self.search_page.book_flight("Tel Aviv", "London")
        self.search_page.select_dates("2025-11-01","2025-12-30")
        time.sleep(6)
        self.search_page.click_search_btn()
        time.sleep(7)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        cheapest_btn = self.driver.find_element(*Locators.SORT_BY_CHEAPEST)
        cheapest_btn.click()
        result = self.search_page.validate_cheapest_flight()
        assert result == True

    @allure.title("חיפוש ללא שדה מוצא")
    @allure.description("בודק שכפתור החיפוש לא פעיל כאשר לא הוזן מוצא")
    @allure.severity(allure.severity_level.NORMAL)
    def test_search_without_origin(self):
        self.login_page.coockies_reject()
        time.sleep(1)
        self.search_page.enter_destination("London")
        time.sleep(1)
        is_enable = self.driver.find_element(*Locators.SEARCH_BUTTON).is_enabled()
        assert not is_enable

