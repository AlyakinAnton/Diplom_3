from selenium.webdriver.common.by import By

class OrderHistoryPageLocators:
    ORDER_CARD = (By.CSS_SELECTOR, '.OrderHistory_listItem')
    ORDER_CARD_TITLE = (By.CSS_SELECTOR, '.OrderHistory_listItem h2')
    ORDER_CARD_ID = (By.CSS_SELECTOR, '.OrderHistory_listItem .text_type_digits-default')