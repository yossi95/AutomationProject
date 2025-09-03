import time

import allure
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
from tests.base_test import BaseTest
from pages.locators import Locators



class TestLogin(BaseTest):

    @allure.title("בדיקת התחברות עם מייל תקני")
    @allure.description("בודק שהמשתמש מועבר לעמוד ההמשך לאחר הזנת מייל תקני ולחיצה על Continue")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_valid_email_login(self):
        self.login_page.coockies_reject()
        time.sleep(5)
        self.login_page.open_login_popup("yossi!paslals")
        res=self.login_page.getErrorMsgEmail()
        assert res=="Please use this format: your@email.com"

    @allure.title("בדיקת התחברות עם חשבון פייסבוק")
    @allure.description("בודק שהלחיצה על Continue with Facebook מובילה למסך ההתחברות של פייסבוק")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_via_facebook_account(self):
     self.login_page.coockies_reject()
     self.login_page.sign_in()
     self.driver.find_element(By.XPATH, *Locators.CONTINUE_WITH_FACEBOOK).click()
     time.sleep(3)
     msg=self.driver.find_element(By.XPATH, *Locators.FACEBOOK_TEXT).text
     assert msg=="התחבר/י לפייסבוק"

    @allure.title("בדיקת שדה אימייל ריק")
    @allure.description("בודק שהמערכת מחזירה הודעת שגיאה כאשר נלחץ Continue בלי למלא אימייל")
    @allure.severity(allure.severity_level.NORMAL)
    def test_insert_email(self):
     self.login_page.coockies_reject()
     self.login_page.sign_in()
     contin_btn = self.driver.find_element(By.CSS_SELECTOR, *Locators.CONTINUE_BTN)
     contin_btn.click()
     time.sleep(6)
     error_msg=self.login_page.getErrorMsgEmail()
     assert error_msg=="Required field"

    @allure.title("בדיקת התחברות עם חשבון גוגל")
    @allure.description("בודק שהמשתמש מועבר למסך התחברות של גוגל לאחר לחיצה על כפתור Continue with Google")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_via_gmail_account(self):
     self.login_page.coockies_reject()
     time.sleep(3)
     self.driver.find_element(By.CSS_SELECTOR,*Locators.SIGN_IN_BTN).click()
     time.sleep(3)
     self.driver.find_element(By.XPATH, *Locators.CONTINUE_WITH_GOOGLE).click()
     time.sleep(3)
     self.driver.find_element(By.CSS_SELECTOR, Locators.GOOGLE_EMAIL_FIELD).click()
     self.driver.find_element(By.CSS_SELECTOR, Locators.GOOGLE_EMAIL_FIELD).send_keys("yossipalsar@gmail.com")
     time.sleep(3)
     self.driver.find_element(By.XPATH, Locators.GOOGLE_NEXT_BTN).click()
     time.sleep(3)
     assert "accounts.google.com" in self.driver.current_url

    @allure.title("בדיקת התחברות שגויה דרך Apple")
    @allure.description("בודק שמוצגת הודעת שגיאה כאשר המשתמש מזין מייל וסיסמה לא תקינים דרך Apple")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_incorrect_email_pass_via_apple_account(self):
         self.login_page.coockies_reject()
         self.driver.find_element(By.CSS_SELECTOR, *Locators.SIGN_IN_BTN).click()
         self.driver.find_element(By.CSS_SELECTOR, *Locators.CONTINUE_WITH_APPLE).click()
         time.sleep(3)
         self.driver.find_element(By.CSS_SELECTOR, Locators.APPLE_EMAIL_FIELD).send_keys("tybvcbc@gmail.com")
         time.sleep(3)
         self.driver.find_element(By.CSS_SELECTOR, *Locators.APPLE_SIGN_IN_BTN).click()
         time.sleep(3)
         self.driver.find_element(By.CSS_SELECTOR, *Locators.APPLE_PASSWORD_FIELD).send_keys("23243432")
         self.driver.find_element(By.CSS_SELECTOR, *Locators.APPLE_SIGN_IN_BTN).click()
         time.sleep(3)
         error_msg=self.driver.find_element(By.CSS_SELECTOR, *Locators.APPLE_ERROR_MSG).text
         assert error_msg=="יש לבדוק את פרטי החשבון שהזנת ולנסות שוב."













