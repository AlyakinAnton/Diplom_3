from page_objects.base_page import BasePage
from locators.main_page_locators import MainPageLocators
import allure

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Кликнуть по кнопке перехода в личный кабинет в хэдере')
    def click_on_personal_account_in_header(self):
        self.click_on_element(MainPageLocators.PERSONAL_ACCOUNT_HEADER)

    @allure.step('Кликнуть по кнопке "Лента заказов" в хэдере')
    def click_header_feed_button(self):
        self.click_on_element(MainPageLocators.HEADER_FEED_LINK)

    @allure.step('Переход на страницу конструктора')
    def click_on_button_constructor(self):
        self.click_on_element(MainPageLocators.CONSTRUCTOR_PAGE_HEADER)

    @allure.step('Получение главного заголовка конструктора')
    def get_text_on_title_of_constructor(self):
        return self.get_text_on_element(MainPageLocators.CONSTRUCTOR_PAGE_HEADER)

    @allure.step('Кликнуть по кнопке "Войти в аккаунт" на главной')
    def click_on_button_login_in_main(self):
        self.click_on_element(MainPageLocators.BUTTON_LOGIN_MAIN)

    @allure.step('Проверить отображение окна о создании заказа')
    def check_displaying_of_confirmation_modal_of_order(self):
        return self.find_element(MainPageLocators.ORDER_CONFIRMATION_NUMBER)

    @allure.step('Кликнуть по ингредиенту')
    def click_on_ingredient(self):
        self.click_on_element(MainPageLocators.INGREDIENT_CARDS)

    @allure.step('Проверить отображение окна "Детали ингредиента"')
    def check_displaying_of_modal_details(self):
        return self.find_element(MainPageLocators.MODAL_DETAILS_TITLE)

    @allure.step('Закрыть окно "Детали ингредиента"')
    def close_modal(self):
        self.click_on_element(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step('Добавить ингредиенты в корзину')
    def drag_and_drop_ingredient_to_order(self):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT_CARDS)
        for ing in ingredients[:2]:
            self.drag_and_drop_element(ing, MainPageLocators.PLACE_FOR_INGREDIENTS)

    @allure.step('Получить количество ингредиентов')
    def get_count_of_ingredients(self):
        return len(self.find_elements(MainPageLocators.INGREDIENT_CARDS))

    @allure.step('Кликнуть на кнопку создания заказа')
    def click_on_button_make_order(self):
        self.click_on_element(MainPageLocators.BUTTON_MAKE_ORDER)