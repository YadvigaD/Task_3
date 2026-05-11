from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from locators.common_locators import CommonLocators


class BasePage:
    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(self.driver, 10)

    def open(self, path = "/"):
        self.driver.get(f"{self.base_url}{path}")

    def wait_for_visible(self, locator):
        return self.wait.until(ec.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(ec.element_to_be_clickable(locator))

    def wait_for_url_contains(self, fragment):
        self.wait.until(ec.url_contains(fragment))

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def type(self, locator, value):
        element = self.wait_for_visible(locator)
        element.clear()
        element.send_keys(value)

    def text(self, locator):
        return self.wait_for_visible(locator).text.strip()

    def find(self, locator):
        return self.driver.find_element(*locator)

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def get_attribute(self, locator, attr_name):
        return self.wait_for_visible(locator).get_attribute(attr_name) or ""

    def is_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(ec.visibility_of_element_located(locator))
        except TimeoutException:
            return False
        return True

    def wait_for_loader_to_disappear(self):
        try:
            WebDriverWait(self.driver, 5).until(
                ec.invisibility_of_element_located(CommonLocators.LOADER_IMAGE)
            )
        except TimeoutException:
            pass

    def close_modal(self):
        self.click(CommonLocators.MODAL_CLOSE_BUTTON)
        self.wait.until(ec.invisibility_of_element_located(CommonLocators.MODAL_OPENED))

    def drag_and_drop(self, source, target):
        script = """
            const source = arguments[0];
            const target = arguments[1];
            const dataTransfer = new DataTransfer();

            source.dispatchEvent(new DragEvent('dragstart', {
                dataTransfer,
                bubbles: true,
                cancelable: true,
            }));

            target.dispatchEvent(new DragEvent('dragenter', {
                dataTransfer,
                bubbles: true,
                cancelable: true,
            }));

            target.dispatchEvent(new DragEvent('dragover', {
                dataTransfer,
                bubbles: true,
                cancelable: true,
            }));

            target.dispatchEvent(new DragEvent('drop', {
                dataTransfer,
                bubbles: true,
                cancelable: true,
            }));

            source.dispatchEvent(new DragEvent('dragend', {
                dataTransfer,
                bubbles: true,
                cancelable: true,
            }));
        """

        try:
            self.driver.execute_script(script, source, target)
        except Exception:
            actions = ActionChains(self.driver)
            actions.click_and_hold(source).pause(0.2).move_to_element(target).pause(0.2).release().perform()

    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def wait_until(self, condition, timeout=10):
        return WebDriverWait(self.driver, timeout).until(condition)

    def int_text(self, locator):
        return int(self.text(locator))

    def wait_for_int_value_greater(self, locator, baseline, timeout=20):
        def _is_greater(_):
            current = self.int_text(locator)
            return current > baseline

        self.wait_until(_is_greater, timeout=timeout)

    def wait_for_numeric_text_not_equal(self, locator, forbidden_value, timeout=30):
        def _is_ready(_):
            value = self.text(locator)
            return value.isdigit() and value != forbidden_value

        self.wait_until(_is_ready, timeout=timeout)
