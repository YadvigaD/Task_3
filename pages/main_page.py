from selenium.webdriver.support import expected_conditions as ec

from locators.common_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    def open_page(self):
        self.open("/")

    def ingredient_card(self, ingredient_name):
        return self.find(MainPageLocators.ingredient_card(ingredient_name))

    def ingredient_counter_value(self, ingredient_name):
        counter = self.find(MainPageLocators.ingredient_counter(ingredient_name))
        return int(counter.text.strip())

    def add_ingredient_to_constructor(self, ingredient_name):
        ingredient = self.ingredient_card(ingredient_name)
        drop_zone = self.find(MainPageLocators.CONSTRUCTOR_DROP_AREA)
        self.scroll_into_view(ingredient)
        self.drag_and_drop(ingredient, drop_zone)

    def open_ingredient_details(self, ingredient_name):
        self.click(MainPageLocators.ingredient_card(ingredient_name))

    def click_place_order(self):
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)

    def wait_for_order_number(self):
        self.wait_until(ec.visibility_of_element_located(MainPageLocators.ORDER_NUMBER_TEXT), timeout=20)
        self.wait_for_numeric_text_not_equal(MainPageLocators.ORDER_NUMBER_TEXT, "9999", timeout=30)
        return self.text(MainPageLocators.ORDER_NUMBER_TEXT)
