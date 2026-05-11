from selenium.webdriver.support import expected_conditions as ec

from locators.common_locators import FeedPageLocators
from pages.base_page import BasePage


class FeedPage(BasePage):
    def open_page(self):
        self.open("/feed")

    def click_first_order(self):
        self.click(FeedPageLocators.FIRST_ORDER_CARD)

    def total_orders_value(self):
        return self.int_text(FeedPageLocators.TOTAL_ORDERS_VALUE)

    def today_orders_value(self):
        return self.int_text(FeedPageLocators.TODAY_ORDERS_VALUE)

    def wait_total_orders_greater_than(self, baseline, timeout=20):
        self.wait_for_int_value_greater(FeedPageLocators.TOTAL_ORDERS_VALUE, baseline, timeout=timeout)

    def wait_today_orders_greater_than(self, baseline, timeout=20):
        self.wait_for_int_value_greater(FeedPageLocators.TODAY_ORDERS_VALUE, baseline, timeout=timeout)

    def modal_order_number(self):
        raw = self.text(FeedPageLocators.ORDER_MODAL_NUMBER)
        return raw.replace("#", "").strip()

    def feed_order_numbers(self):
        numbers = self.find_all(FeedPageLocators.FEED_ORDER_NUMBERS)
        result = []
        for item in numbers:
            result.append(item.text.strip())
        return result

    def is_order_in_work(self, order_number):
        items = self.find_all(FeedPageLocators.IN_WORK_ORDER_ITEMS)
        normalized = order_number.lstrip("0")
        for item in items:
            value = item.text.strip().lstrip("0")
            if value == normalized:
                return True
        return False

    def wait_for_order_in_work(self, order_number, timeout=20):
        normalized = order_number.lstrip("0")
        self.wait_until(
            ec.presence_of_element_located(FeedPageLocators.in_work_order_item(normalized)),
            timeout=timeout,
        )
