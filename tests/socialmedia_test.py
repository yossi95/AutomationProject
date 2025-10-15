import time
from faulthandler import is_enabled

import allure
from selenium.webdriver.common.by import By
from tests.base_test import BaseTest
from pages.locators import Locators

class TestSocialMedia(BaseTest):

    @allure.title("לחיצה על כפתור פייסבוק")
    @allure.description("בודק שלחיצה על כפתור פייסבוק עובדת")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_pass_to_facebook_page(self):
        self.login_page.coockies_reject()
        time.sleep(2)
        self.driver.find_element(*Locators.FACEBOOK_PAGE_BTN).click()
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(3)
        msg=self.driver.find_element(*Locators.FACEBOOK_TEXT2).text
        assert  msg== "לראות עוד מהפרופיל Kiwi.com"

    @allure.title("לחיצה על כפתור אינסטגרם")
    @allure.description("בודק שלחיצה על כפתור אינסטגרם עובדת")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_pass_to_instegram_page(self):
            self.login_page.coockies_reject()
            time.sleep(2)
            self.driver.find_element(*Locators.INSTEGRAM_BTN).click()
            self.driver.switch_to.window(self.driver.window_handles[-1])
            time.sleep(3)
            current_url = self.driver.current_url
            assert current_url == "https://www.instagram.com/kiwicom247/"

    @allure.title("לחיצה על כפתור טוויטר")
    @allure.description("בודק שלחיצה על כפתור טוויטר עובדת")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_pass_to_twitter_page(self):
        self.login_page.coockies_reject()
        time.sleep(2)
        self.driver.find_element(*Locators.TWITTER_BTN).click()
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(3)
        current_url = self.driver.current_url
        assert current_url == "https://x.com/kiwicom247"

    @allure.title("לחיצה על כפתור לינקדין")
    @allure.description("בודק שלחיצה על כפתור לינקדין עובדת")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_pass_to_linkedin_page(self):
        self.login_page.coockies_reject()
        time.sleep(2)
        self.driver.find_element(*Locators.LINKEDIN_BTN).click()
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(3)
        current_url = self.driver.current_url
        assert current_url == "https://www.linkedin.com/company/kiwi.com"

    @allure.title("לחיצה על כפתור חנות אפלקציות")
    @allure.description("בודק שלחיצה על כפתור חנות אפלקציות עובדת עובדת")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_pass_to_google_play_page(self):
        self.login_page.coockies_reject()
        time.sleep(2)
        self.driver.find_element(*Locators.GOOGLE_PLAY_BTN).click()
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(3)
        current_url = self.driver.current_url
        assert 'play.google.com' in current_url

    @allure.title("לחיצה על מעבר ל-App store")
    @allure.description("בודק שהמעבר מתבצע")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_pass_to_app_store_page(self):
        self.login_page.coockies_reject()
        time.sleep(2)
        self.driver.find_element(*Locators.APP_STORE_BTN).click()
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(3)
        current_url = self.driver.current_url
        assert current_url in "apps.apple"