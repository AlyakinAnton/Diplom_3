from page_objects.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
import allure


class FeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Получаем общий счётчик выполненых заказов")
    def get_all_time_orders_count(self):
        return int(self.get_text(FeedPageLocators.ORDERS_COUNTER_ALL_TIME))

    @allure.step("Получаем сегодняшний счётчик выполненних заказов")
    def get_today_orders_count(self):
        return int(self.get_text(FeedPageLocators.ORDERS_COUNTER_TODAY))

    @allure.step("Ищем новый заказ в секции 'В работе'")
    def find_new_order_in_progress(self, order_id):
        locator = (FeedPageLocators.NEW_ORDER_ID_LOCATOR_TEMPLATE[0],
                  FeedPageLocators.NEW_ORDER_ID_LOCATOR_TEMPLATE[1].replace("#{order_id}", str(order_id)))
        try:
            self.wait_until_visible(locator)
            return True
        except Exception:
            return False