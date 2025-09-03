from operator import truediv

from selenium.webdriver.common.by import By
from pages.BasePage import BasePage
import time
from pages.locators import Locators

class SearchPage(BasePage):
    ORIGIN_INPUT = (By.CSS_SELECTOR, "#origin")
    DEST_INPUT = (By.CSS_SELECTOR, "#destination")
    DATE_OPEN = (By.CSS_SELECTOR, "[data-test='SearchDateInput-open']")
    CURRENCY_AREA = (By.CSS_SELECTOR, "[data-test='TopNav-RegionalSettingsButton']")
    CURRENCY_BTN = (By.CSS_SELECTOR, "#tab-1")
    CURRENCY_TYPE = (By.XPATH, "//*[@id='panel-1']/ul/li[4]/div/div/div/p[1]")
    LANGUAGE_TYPE = (By.XPATH, "// span[text() = 'Español' or text() = 'English']")
    EXPLORE_BTN=(By.CSS_SELECTOR, "[data-test='LandingSearchButton']")
    HELP_BTN = (By.CSS_SELECTOR, "[data-test='TopNav-HelpButton']")
    CLICK_ORIGIN_INPUT=(By.XPATH, "//div[@data-test='PlacePickerRow-wrapper']//div[contains(text(),'Tel Aviv')]")

    def click_search_btn(self):
        self.driver.find_element(*self.EXPLORE_BTN).click()

    def book_flight(self, origin, destination, departure_date,return_date):
            self.driver.find_element(*self.ORIGIN_INPUT).send_keys(origin)
            time.sleep(5)
            self.driver.find_element(By.XPATH, *Locators.CLICK_ORIGIN_INPUT).click()
            time.sleep(3)
            self.driver.find_element(*self.DEST_INPUT).send_keys(destination)
            time.sleep(2)
            self.driver.find_element(By.XPATH, *Locators.CLICK_DEST_INPUT).click()
            time.sleep(3)
            self.driver.find_element(*self.DATE_OPEN).click()
            time.sleep(2)
            dep_selector = f"div[data-test='CalendarDay-{departure_date}']"
            self.driver.find_element(By.CSS_SELECTOR, dep_selector).click()
            time.sleep(2)
            ret_selector = f"div[data-test='CalendarDay-{return_date}']"
            self.driver.find_element(By.CSS_SELECTOR, ret_selector).click()
            time.sleep(2)
            self.driver.find_element(*self.SEARCH_BUTTON).click()
            time.sleep(5)

    def change_currency(self):
        self.click(self.CURRENCY_AREA)
        self.click(self.CURRENCY_BTN)
        self.click(self.CURRENCY_TYPE)
        time.sleep(3)

    def region_country(self):
        self.click(self.CURRENCY_AREA)
        time.sleep(3)
        language_option=self.grid_state("chile","Español")

        time.sleep(3)
        return language_option

    def grid_state(self, selected_country,language_name):
        countries = self.driver.find_elements(By.CSS_SELECTOR, *Locators.COUNTRY_SELECT)

        for country in countries:
            if selected_country.lower() in country.text.lower():
                country.click()
                time.sleep(1)
                language_option = country.find_element(By.XPATH, f".//*[contains(text(), '{language_name}')]")
                language_option.click()
                time.sleep(1)
                return language_option.text



    def add_passenger(self):
        self.book_flight("Tel Aviv", "London", "29","31")
        self.driver.find_element(By.CSS_SELECTOR,*Locators.PASSENGERS_BUTTON).click()
        element=self.driver.find_element(By.CSS_SELECTOR,*Locators.ADD_ADULT_BTN)
        time.sleep(3)
        element.click()
        time.sleep(3)
        num_of_adults = self.driver.find_element(By.CSS_SELECTOR,*Locators.ADULT_VALUE ).get_attribute("value")
        return num_of_adults

    def max_passengers(self):
        self.book_flight("Tel Aviv", "London", "29","31")
        self.driver.find_element(By.CSS_SELECTOR, *Locators.PASSENGERS_BUTTON).click()
        element = self.driver.find_element(By.CSS_SELECTOR, *Locators.ADD_ADULT_BTN)
        count = 0
        while element.is_enabled():
            element.click()
            count += 1
        return count

    def one_way_ticket(self):

        self.driver.find_element(By.CSS_SELECTOR,*Locators.ONE_WAY_BTN).click()
        time.sleep(2)
        self.driver.find_element(By.CSS_SELECTOR,*Locators.ONE_WAY_DROPDOWN).click()

    def enter_destination(self, city):
        self.driver.find_element(*self.DEST_INPUT).send_keys(city)
        time.sleep(2)
        self.driver.find_element(By.XPATH,  *Locators.CLICK_DEST_INPUT).click()


    def change_slider(self):
        self.driver.find_element(By.XPATH, "//*[@id='results-view']/div/div/div/div[1]/div/div/div[13]/div/div[1]/div[2]/button").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH,"[data-test='RadioWrapper-2'] .track").click()


    def cheapest_fly(self):
        self.driver.find_element(By.XPATH,*Locators.CHEAP_FLY_BTN).click()
        time.sleep(3)
        price = self.driver.find_element(By.XPATH, *Locators.PRICE_FLY).text
        return price

    def validate_cheapest_flight(self):
        prices_elements = self.driver.find_elements(By.CSS_SELECTOR, *Locators.RESULT_CARD_PRICE)
        prices = []

        for el in prices_elements:
            price_text = ''.join(filter(str.isdigit, el.text))
            if price_text:
                prices.append(int(price_text))

        if prices[0] == min(prices):
            return True

        return False




