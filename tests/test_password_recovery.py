import allure

from locators.common_locators import ResetPasswordPageLocators
from pages.login_page import LoginPage
from pages.password_recovery_page import PasswordRecoveryPage


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Переход на страницу восстановления пароля")
    def test_navigate_to_forgot_password_page(self, driver, base_url):
        login_page = LoginPage(driver, base_url)
        login_page.open_page()
        login_page.click_forgot_password()

        recovery_page = PasswordRecoveryPage(driver, base_url)
        recovery_page.wait_for_visible(ResetPasswordPageLocators.PAGE_TITLE)
        recovery_page.wait_for_url_contains("/forgot-password")

    @allure.title("Ввод email и клик по кнопке Восстановить")
    def test_enter_email_and_submit_restore(self, driver, base_url):
        recovery_page = PasswordRecoveryPage(driver, base_url)
        recovery_page.open_forgot_password()
        recovery_page.enter_email_and_submit("student@example.com")

        recovery_page.wait_for_url_contains("/reset-password")
        assert recovery_page.is_visible(ResetPasswordPageLocators.CODE_INPUT)

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным")
    def test_show_hide_password_marks_input_active(self, driver, base_url):
        recovery_page = PasswordRecoveryPage(driver, base_url)
        recovery_page.open_forgot_password()
        recovery_page.enter_email_and_submit("student@example.com")

        recovery_page.click_show_hide_password()
        assert recovery_page.is_password_input_active()
