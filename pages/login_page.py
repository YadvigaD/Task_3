from locators.common_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    def open_page(self):
        self.open("/login")

    def login(self, email, password):
        self.type(LoginPageLocators.EMAIL_INPUT, email)
        self.type(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)

    def click_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)
