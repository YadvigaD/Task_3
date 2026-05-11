import allure

from locators.common_locators import CommonLocators, FeedPageLocators, MainPageLocators
from pages.main_page import MainPage


@allure.feature("Проверка основного функционала")
class TestConstructor:
    @allure.title("Переход по клику на Конструктор")
    def test_open_constructor_from_feed(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open("/feed")
        main_page.click(CommonLocators.HEADER_CONSTRUCTOR_LINK)

        main_page.wait_for_url_contains("/")
        assert main_page.is_visible(MainPageLocators.PAGE_TITLE)

    @allure.title("Переход по клику на Лента заказов")
    def test_open_feed_from_constructor(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open_page()
        main_page.click(CommonLocators.HEADER_FEED_LINK)

        main_page.wait_for_url_contains("/feed")
        assert main_page.is_visible(FeedPageLocators.PAGE_TITLE)

    @allure.title("Клик по ингредиенту открывает всплывающее окно")
    def test_ingredient_click_opens_modal(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open_page()
        main_page.open_ingredient_details("Краторная булка N-200i")

        assert main_page.is_visible(MainPageLocators.INGREDIENT_DETAILS_TITLE)

    @allure.title("Всплывающее окно с деталями ингредиента закрывается по крестику")
    def test_ingredient_modal_closes_by_cross(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open_page()
        main_page.open_ingredient_details("Краторная булка N-200i")
        main_page.close_modal()

        assert not main_page.is_visible(CommonLocators.MODAL_OPENED, timeout=2)

    @allure.title("При добавлении ингредиента увеличивается его каунтер")
    def test_ingredient_counter_increases_after_add(self, driver, base_url):
        main_page = MainPage(driver, base_url)
        main_page.open_page()

        ingredient_name = "Соус Spicy-X"
        before = main_page.ingredient_counter_value(ingredient_name)
        main_page.add_ingredient_to_constructor(ingredient_name)
        after = main_page.ingredient_counter_value(ingredient_name)

        assert after > before

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_user_can_place_order(
        self,
        driver,
        base_url,
        created_and_logged_user,
        place_order,
    ):
        order_number = place_order()
        assert order_number.isdigit()
