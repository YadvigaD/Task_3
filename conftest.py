import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from api.user_api import UserApiClient, UserCredentials
from data.urls_data import BASE_URL
from data.user_data import DEFAULT_PASSWORD, DEFAULT_USER_NAME, generate_unique_email
from locators.common_locators import MainPageLocators
from pages.login_page import LoginPage
from pages.main_page import MainPage


@pytest.fixture(params=["chrome", "firefox"])
def browser_name(request):
    return request.param


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def driver(browser_name):
    headless = True

    if browser_name == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        driver_instance = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver_instance = webdriver.Firefox(options=options)
        driver_instance.set_window_size(1920, 1080)

    driver_instance.implicitly_wait(3)
    yield driver_instance
    driver_instance.quit()


@pytest.fixture
def api_client(base_url):
    return UserApiClient(base_url)


@pytest.fixture
def created_user(api_client):
    credentials = UserCredentials(
        email=generate_unique_email(),
        password=DEFAULT_PASSWORD,
        name=DEFAULT_USER_NAME,
    )
    response = api_client.create_user(credentials)
    access_token = response["accessToken"]

    yield credentials

    api_client.delete_user(access_token)


@pytest.fixture
def login_user(driver, base_url):
    def _login(email, password):
        page = LoginPage(driver, base_url)
        page.open_page()
        page.login(email, password)
        MainPage(driver, base_url).wait_for_visible(MainPageLocators.PAGE_TITLE)

    return _login


@pytest.fixture
def created_and_logged_user(
    created_user,
    login_user,
):
    login_user(created_user.email, created_user.password)
    return created_user


@pytest.fixture
def place_order(driver, base_url):
    def _place_order():
        page = MainPage(driver, base_url)
        page.open_page()
        page.wait_for_loader_to_disappear()

        # Bun usually increases counter by 2, filling by 1.
        page.add_ingredient_to_constructor("Краторная булка N-200i")
        page.add_ingredient_to_constructor("Соус Spicy-X")
        page.click_place_order()

        order_number = page.wait_for_order_number()
        page.close_modal()

        return order_number

    return _place_order
