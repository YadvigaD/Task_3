from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from locators.common_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    def open_page(self):
        self.open("/")

    def ingredient_card(self, ingredient_name):
        return self.find(
            (
                By.XPATH,
                f"//a[contains(@href,'/ingredient/') and .//p[normalize-space()='{ingredient_name}']]",
            )
        )

    def ingredient_counter_value(self, ingredient_name):
        counter = self.find(
            (
                By.XPATH,
                f"//a[contains(@href,'/ingredient/') and .//p[normalize-space()='{ingredient_name}']]//p[contains(@class,'counter_counter__num')]",
            )
        )
        return int(counter.text.strip())

    def add_ingredient_to_constructor(self, ingredient_name):
        ingredient = self.ingredient_card(ingredient_name)
        drop_zone = self.find(MainPageLocators.CONSTRUCTOR_DROP_AREA)
        self.scroll_into_view(ingredient)
        self.drag_and_drop(ingredient, drop_zone)

    def open_ingredient_details(self, ingredient_name):
        self.click(
            (
                By.XPATH,
                f"//a[contains(@href,'/ingredient/') and .//p[normalize-space()='{ingredient_name}']]",
            )
        )

    def click_place_order(self):
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)

    def wait_for_order_number(self):
        self.wait_until(ec.visibility_of_element_located(MainPageLocators.ORDER_NUMBER_TEXT), timeout=20)

        def _number_is_ready(driver):
            value = driver.find_element(*MainPageLocators.ORDER_NUMBER_TEXT).text.strip()
            return value.isdigit() and value != "9999"

        self.wait_until(_number_is_ready, timeout=30)
        return self.text(MainPageLocators.ORDER_NUMBER_TEXT)
