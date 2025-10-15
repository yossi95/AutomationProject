import time

from selenium.webdriver.common.by import By
from pages.BasePage import BasePage

class LoginPage(BasePage):
    LOGIN_BUTTON = (By.XPATH, "//div[contains(text(), 'Sign in')]")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    COOKIS_BTN = (By.XPATH, "//*[@id='cookies_accept']/div")
    CONTINUE_BTN=(By.CSS_SELECTOR, "button[data-test='MagicLogin-Continue']")
    ERROR_MSG_EMAIL=(By.XPATH, "//p[text()='Please use this format: your@email.com']")
    MISSING_EMAIL=(By.XPATH, "//p[text()='Required field']")

    def open_login_popup(self,email):

        self.driver.find_element(*self.LOGIN_BUTTON).click()
        time.sleep(3)
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)
        self.driver.find_element(*self.CONTINUE_BTN).click()
        time.sleep(3)


    def coockies_reject(self):
        self.click(self.COOKIS_BTN)

    def getErrorMsgEmail(self):
            time.sleep(5)
            return self.driver.find_element(*self.ERROR_MSG_EMAIL).text

    def get_error_missing_email(self):
            time.sleep(5)
            return self.driver.find_element(*self.MISSING_EMAIL).text


    def sign_in(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()
        time.sleep(3)

    def facebook_login(self,username,password):
        self.driver.find_element(By.CSS_SELECTOR,"#email").send_keys(username)
        self.driver.find_element(By.CSS_SELECTOR,"#pass").send_keys(password)





