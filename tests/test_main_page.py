from page_objects.main_page import MainPage
from conftest import *
import allure


class TestMainPage:
    @allure.title("Переход по клику на конструктор")
    def test_navigate_to_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_constructor()

    @allure.title("Переход по клику на ленту заказов")
    def test_navigate_to_feed(self, driver):
        main_page = MainPage(driver)
        main_page.go_to_feed()

    @allure.title("Проверка появления окна с деталями ингредиента")
    def test_show_ingredient_details(self, driver):
        main_page = MainPage(driver)
        main_page.open_ingredient_card()
        assert main_page.is_modal_visible()

    @allure.title("Проверка закрытия окна с деталями ингредиента")
    def test_close_ingredient_details(self, driver):
        main_page = MainPage(driver)
        main_page.open_ingredient_card()
        main_page.close_modal()
        assert not main_page.is_modal_visible()

    @allure.title("Проверка увеличения счётчика ингредиентов при добавлении")
    def test_increment_ingredient_counter(self, driver):
        main_page = MainPage(driver)
        initial_count = main_page.get_ingredient_count()
        main_page.add_ingredient_to_cart()
        final_count = main_page.get_ingredient_count()
        assert final_count > initial_count