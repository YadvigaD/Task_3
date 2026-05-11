from locators.common_locators import ForgotPasswordPageLocators, ResetPasswordPageLocators
from pages.base_page import BasePage


class PasswordRecoveryPage(BasePage):
    def open_forgot_password(self):
        self.open("/forgot-password")

    def enter_email_and_submit(self, email):
        self.type(ForgotPasswordPageLocators.EMAIL_INPUT, email)
        self.click(ForgotPasswordPageLocators.RESTORE_BUTTON)

    def click_show_hide_password(self):
        self.click(ResetPasswordPageLocators.SHOW_HIDE_PASSWORD_BUTTON)

    def is_password_input_active(self):
        classes = self.get_attribute(ResetPasswordPageLocators.PASSWORD_INPUT_CONTAINER, "class")
        return "input_status_active" in classes
