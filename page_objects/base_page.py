from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Ожидание видимости элемента")
    def wait_until_visible(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    @allure.step("Нажатие на элемент")
    def click_element(self, locator):
        element = self.wait_until_visible(locator)
        action = ActionChains(self.driver)
        action.move_to_element(element).click().perform()

    @allure.step("Отправка значения в поле ввода")
    def enter_text(self, locator, text):
        element = self.wait_until_visible(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Драг-н-дроп элемента")
    def drag_and_drop(self, from_locator, to_locator):
        src_element = self.wait_until_visible(from_locator)
        dst_element = self.wait_until_visible(to_locator)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(src_element, dst_element).perform()

    @allure.step("Получение текста элемента")
    def get_text(self, locator):
        return self.wait_until_visible(locator).text