import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def click(self, locator):
        time.sleep(1)
        self.driver.find_element(*locator).click()

    def fill_input(self, locator, text):
        time.sleep(1)
        el = self.driver.find_element(*locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        time.sleep(1)
        return self.driver.find_element(*locator).text

    def is_displayed(self, locator):
        time.sleep(1)
        try:
            return self.driver.find_element(*locator).is_displayed()
        except:
            return False

    def is_enabled(self, locator):
        time.sleep(1)
        try:
            return self.driver.find_element(*locator).is_enabled()
        except:
            return False

    def count_elements(self, locator):
        time.sleep(1)
        return len(self.driver.find_elements(*locator))
