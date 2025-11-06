from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.action_chains import ActionChains
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Кликнуть на элемент')
    def click_on_element(self, locator):
        element = WebDriverWait(self.driver, 10).until(ec.element_to_be_clickable(locator))
        element.click()

    @allure.step('Найти список элементов')
    def find_elements(self, locator):
        elements = WebDriverWait(self.driver, 10).until(ec.presence_of_all_elements_located(locator))
        return elements

    @allure.step('Найти элемент')
    def find_element(self, locator):
        element = WebDriverWait(self.driver, 10).until(ec.presence_of_element_located(locator))
        return element

    @allure.step('Получить текст элемента')
    def get_text_on_element(self, locator):
        element = self.find_element(locator)
        return element.text