from page_objects.base_page import BasePage
from locators.main_page_locators import MainPageLocators
import allure


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Кликаем на ссылку Конструктор")
    def go_to_constructor(self):
        self.click_element(MainPageLocators.BUTTON_CONSTRUCTOR)

    @allure.step("Кликаем на ссылку Лента заказов")
    def go_to_feed(self):
        self.click_element(MainPageLocators.FEED_BUTTON)

    @allure.step("Открываем карточку ингредиента")
    def open_ingredient_card(self):
        self.click_element(MainPageLocators.INGREDIENT_CARD)

    @allure.step("Закрываем детальное окно ингредиента")
    def close_modal(self):
        self.click_element(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step("Добавляем ингредиент в корзину")
    def add_ingredient_to_cart(self):
        card = self.wait_until_visible(MainPageLocators.INGREDIENT_CARD)
        basket = self.wait_until_visible(MainPageLocators.COUNTER_FOR_INGREDIENTS)
        self.drag_and_drop(card, basket)

    @allure.step("Получаем количество ингредиентов в корзине")
    def get_ingredient_count(self):
        return int(self.get_text(MainPageLocators.COUNTER_FOR_INGREDIENTS))