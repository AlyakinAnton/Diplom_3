from page_objects.feed_page import FeedPage
from page_objects.main_page import MainPage
from conftest import *
import allure


class TestFeedPage:
    @allure.title("Проверка увеличения общего счётчика заказов")
    def test_total_orders_counter_increased(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.create_new_order()
        initial_count = feed_page.get_all_time_orders_count()
        feed_page.refresh()
        current_count = feed_page.get_all_time_orders_count()
        assert current_count > initial_count

    @allure.title("Проверка увеличения дневного счётчика заказов")
    def test_daily_orders_counter_increased(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.create_new_order()
        initial_count = feed_page.get_today_orders_count()
        feed_page.refresh()
        current_count = feed_page.get_today_orders_count()
        assert current_count > initial_count

    @allure.title("Проверка наличия нового заказа в разделе 'В работе'")
    def test_new_order_in_working_area(self, driver):
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)
        main_page.create_new_order()
        new_order_id = main_page.get_last_created_order_id()
        found = feed_page.find_new_order_in_progress(new_order_id)
        assert found, f"Недавно созданный заказ №{new_order_id} не обнаружен в разделе 'В работе'"