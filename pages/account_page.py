from locators.common_locators import AccountPageLocators
from pages.base_page import BasePage


class AccountPage(BasePage):
    def open_profile(self):
        self.open("/account/profile")

    def open_order_history(self):
        self.click(AccountPageLocators.ORDER_HISTORY_LINK)

    def logout(self):
        self.click(AccountPageLocators.LOGOUT_BUTTON)

    def first_history_order_number(self):
        number_text = self.text(AccountPageLocators.FIRST_HISTORY_ORDER_NUMBER)
        return number_text.replace("#", "").strip()
