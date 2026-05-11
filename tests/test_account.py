import allure

from locators.common_locators import AccountPageLocators, CommonLocators, LoginPageLocators
from pages.account_page import AccountPage
from pages.main_page import MainPage


@allure.feature("Личный кабинет")
class TestAccount:
    @allure.title("Переход по клику на Личный кабинет")
    def test_open_personal_account(self, driver, base_url, created_and_logged_user):
        main_page = MainPage(driver, base_url)
        main_page.click(CommonLocators.HEADER_ACCOUNT_LINK)

        account_page = AccountPage(driver, base_url)
        account_page.wait_for_url_contains("/account/profile")
        assert account_page.is_visible(AccountPageLocators.PROFILE_LINK)

    @allure.title("Переход в раздел История заказов")
    def test_open_order_history(self, driver, base_url, created_and_logged_user):
        main_page = MainPage(driver, base_url)
        main_page.click(CommonLocators.HEADER_ACCOUNT_LINK)

        account_page = AccountPage(driver, base_url)
        account_page.open_order_history()

        account_page.wait_for_url_contains("/account/order-history")
        assert account_page.is_visible(AccountPageLocators.ORDER_HISTORY_LINK)

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, base_url, created_and_logged_user):
        main_page = MainPage(driver, base_url)
        main_page.click(CommonLocators.HEADER_ACCOUNT_LINK)

        account_page = AccountPage(driver, base_url)
        account_page.logout()

        account_page.wait_for_url_contains("/login")
        assert account_page.is_visible(LoginPageLocators.LOGIN_BUTTON)
