from selenium.webdriver.common.by import By


class CommonLocators:
    HEADER_CONSTRUCTOR_LINK = (
        By.XPATH,
        "//header//a[.//p[normalize-space()='Конструктор']]",
    )
    HEADER_FEED_LINK = (
        By.XPATH,
        "//header//a[.//p[normalize-space()='Лента Заказов']]",
    )
    HEADER_ACCOUNT_LINK = (
        By.XPATH,
        "//header//a[.//p[normalize-space()='Личный Кабинет']]",
    )
    MODAL_OPENED = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened']")
    MODAL_CLOSE_BUTTON = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened'] button[class*='Modal_modal__close']",
    )
    LOADER_IMAGE = (By.CSS_SELECTOR, "img[alt='loading animation']")


class LoginPageLocators:
    PAGE_TITLE = (By.XPATH, "//h2[normalize-space()='Вход']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[normalize-space()='Восстановить пароль']")


class ForgotPasswordPageLocators:
    PAGE_TITLE = (By.XPATH, "//h2[normalize-space()='Восстановление пароля']")
    EMAIL_INPUT = (
        By.XPATH,
        "//h2[normalize-space()='Восстановление пароля']/following::input[1]",
    )
    RESTORE_BUTTON = (By.XPATH, "//button[normalize-space()='Восстановить']")


class ResetPasswordPageLocators:
    PAGE_TITLE = (By.XPATH, "//h2[normalize-space()='Восстановление пароля']")
    PASSWORD_INPUT = (
        By.XPATH,
        "//h2[normalize-space()='Восстановление пароля']/following::input[1]",
    )
    PASSWORD_INPUT_CONTAINER = (
        By.XPATH,
        "(//h2[normalize-space()='Восстановление пароля']/following::input[1]/ancestor::div[contains(@class,'input')][1])",
    )
    SHOW_HIDE_PASSWORD_BUTTON = (
        By.XPATH,
        "(//h2[normalize-space()='Восстановление пароля']/following::div[contains(@class,'input__icon')])[1]",
    )
    CODE_INPUT = (
        By.XPATH,
        "//h2[normalize-space()='Восстановление пароля']/following::input[2]",
    )


class MainPageLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Соберите бургер']")
    CONSTRUCTOR_DROP_AREA = (
        By.CSS_SELECTOR,
        "ul[class*='BurgerConstructor_basket__list']",
    )
    LOGIN_TO_ACCOUNT_BUTTON = (By.XPATH, "//button[normalize-space()='Войти в аккаунт']")
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ']")
    INGREDIENT_DETAILS_TITLE = (By.XPATH, "//h2[normalize-space()='Детали ингредиента']")
    ORDER_NUMBER_TEXT = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened'] h2.text_type_digits-large",
    )
    ORDER_CONFIRMATION_TEXT = (
        By.XPATH,
        "//section[contains(@class,'Modal_modal_opened')]//p[contains(normalize-space(),'идентификатор заказа')]",
    )

    @staticmethod
    def ingredient_card(ingredient_name):
        return (
            By.XPATH,
            f"//a[contains(@href,'/ingredient/') and .//p[normalize-space()='{ingredient_name}']]",
        )

    @staticmethod
    def ingredient_counter(ingredient_name):
        return (
            By.XPATH,
            f"//a[contains(@href,'/ingredient/') and .//p[normalize-space()='{ingredient_name}']]//p[contains(@class,'counter_counter__num')]",
        )


class AccountPageLocators:
    ORDER_HISTORY_LINK = (By.XPATH, "//a[normalize-space()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Выход']")
    PROFILE_LINK = (By.XPATH, "//a[normalize-space()='Профиль']")
    FIRST_HISTORY_ORDER_LINK = (
        By.XPATH,
        "(//main//a[contains(@href,'/account/order-history/')])[1]",
    )
    FIRST_HISTORY_ORDER_NUMBER = (
        By.XPATH,
        "((//main//a[contains(@href,'/account/order-history/')])[1]//p[starts-with(normalize-space(), '#')])[1]",
    )


class FeedPageLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Лента заказов']")
    FIRST_ORDER_CARD = (By.CSS_SELECTOR, "ul[class*='OrderFeed_list'] li a")
    FEED_ORDER_NUMBERS = (
        By.XPATH,
        "//ul[contains(@class,'OrderFeed_list')]//p[starts-with(normalize-space(), '#')]",
    )
    TOTAL_ORDERS_LABEL = (By.XPATH, "//p[normalize-space()='Выполнено за все время:']")
    TOTAL_ORDERS_VALUE = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']/following-sibling::p",
    )
    TODAY_ORDERS_VALUE = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p",
    )
    IN_WORK_LIST = (By.XPATH, "//p[normalize-space()='В работе:']/following-sibling::ul")
    ORDER_MODAL_NUMBER = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened'] p.text_type_digits-default",
    )
    IN_WORK_ORDER_ITEMS = (By.XPATH, "//p[normalize-space()='В работе:']/following-sibling::ul/li")

    @staticmethod
    def in_work_order_item(order_number):
        return (
            By.XPATH,
            f"//p[normalize-space()='В работе:']/following-sibling::ul/li[contains(normalize-space(), '{order_number}')]",
        )
