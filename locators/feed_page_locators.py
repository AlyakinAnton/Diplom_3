from selenium.webdriver.common.by import By

class FeedPageLocators:
    ORDERS_COUNTER_ALL_TIME = (By.XPATH, "//div[contains(@class,'orders-count-all-time')]")
    ORDERS_COUNTER_TODAY = (By.XPATH, "//div[contains(@class,'orders-count-today')]")
    ORDER_IN_PROGRESS_SECTION = (By.XPATH, "//div[contains(@class,'in-progress')]")
    NEW_ORDER_ID_LOCATOR_TEMPLATE = (By.XPATH, ".//*[text()='#{order_id}']")