import allure
from selenium.webdriver.support.ui import WebDriverWait

from locators.common_locators import CommonLocators, FeedPageLocators
from pages.account_page import AccountPage
from pages.feed_page import FeedPage
from pages.main_page import MainPage


def _normalize_number(value):
    cleaned = value.replace("#", "").strip()
    return int(cleaned.lstrip("0") or "0")


@allure.feature("Раздел Лента заказов")
class TestFeed:
    @allure.title("Клик по заказу открывает всплывающее окно с деталями")
    def test_order_click_opens_details_modal(self, driver, base_url):
        feed_page = FeedPage(driver, base_url)
        feed_page.open_page()
        feed_page.wait_for_visible(FeedPageLocators.FIRST_ORDER_CARD)
        feed_page.click_first_order()

        assert feed_page.is_visible(CommonLocators.MODAL_OPENED)
        assert feed_page.modal_order_number()

    @allure.title("Заказ из Истории заказов отображается в Ленте заказов")
    def test_order_from_history_is_visible_in_feed(
        self,
        driver,
        base_url,
        created_and_logged_user,
        place_order,
    ):
        created_order_number = _normalize_number(place_order())

        main_page = MainPage(driver, base_url)
        main_page.click(CommonLocators.HEADER_ACCOUNT_LINK)

        account_page = AccountPage(driver, base_url)
        account_page.open_order_history()
        account_order_number = _normalize_number(account_page.first_history_order_number())

        feed_page = FeedPage(driver, base_url)
        feed_page.open_page()
        numbers = feed_page.feed_order_numbers()
        normalized_numbers = {_normalize_number(item) for item in numbers}

        assert created_order_number == account_order_number
        assert created_order_number in normalized_numbers

    @allure.title("После создания заказа увеличивается счетчик Выполнено за все время")
    def test_total_counter_increases_after_new_order(
        self,
        driver,
        base_url,
        created_and_logged_user,
        place_order,
    ):
        feed_page = FeedPage(driver, base_url)
        feed_page.open_page()
        before_total = feed_page.total_orders_value()

        place_order()

        feed_page.open_page()
        WebDriverWait(driver, 20).until(
            lambda drv: int(
                drv.find_element(*FeedPageLocators.TOTAL_ORDERS_VALUE).text.strip()
            )
            > before_total
        )
        after_total = feed_page.total_orders_value()

        assert after_total > before_total

    @allure.title("После создания заказа увеличивается счетчик Выполнено за сегодня")
    def test_today_counter_increases_after_new_order(
        self,
        driver,
        base_url,
        created_and_logged_user,
        place_order,
    ):
        feed_page = FeedPage(driver, base_url)
        feed_page.open_page()
        before_today = feed_page.today_orders_value()

        place_order()

        feed_page.open_page()
        WebDriverWait(driver, 20).until(
            lambda drv: int(
                drv.find_element(*FeedPageLocators.TODAY_ORDERS_VALUE).text.strip()
            )
            > before_today
        )
        after_today = feed_page.today_orders_value()

        assert after_today > before_today

    @allure.title("После оформления заказ появляется в разделе В работе")
    def test_order_appears_in_work_section(
        self,
        driver,
        base_url,
        created_and_logged_user,
        place_order,
    ):
        order_number = place_order()

        feed_page = FeedPage(driver, base_url)
        feed_page.open_page()
        feed_page.wait_for_order_in_work(order_number)

        assert feed_page.is_order_in_work(order_number)
