from selenium.webdriver.common.by import By

class FeedPageLocators:
    SECTION_ORDERS_LIST = (By.CSS_SELECTOR, '.OrderFeed_list')
    TITLE_OF_ORDERS_FEED = (By.CSS_SELECTOR, '.OrderFeed_orderFeed h1')
    ORDER_IN_FEED = (By.CSS_SELECTOR, '.OrderHistory_listItem li')
    MODAL_ORDER = (By.CSS_SELECTOR, '.Modal_modal_opened .Modal_orderBox')
    TITLE_OF_MODAL_ORDER = (By.CSS_SELECTOR, '.Modal_modal_opened .Modal_orderBox h2')
    QUANTITY_OF_ORDERS = (By.CSS_SELECTOR, '.completed-count p:nth-child(2)')
    DAILY_QUANTITY_OF_ORDERS = (By.CSS_SELECTOR, '.today-completion-count p:nth-child(2)')
    ORDER_IN_PROGRESS = (By.CSS_SELECTOR, '.OrderFeed_orderListReady li')
    NUMBER_OF_ORDER_IN_PROGRESS = (By.CSS_SELECTOR, '.OrderFeed_orderListReady li .text_type_digits-default')
    ID_ORDER_CARD_IN_FEED_WITH_SUBSTITUTIONS = (By.CSS_SELECTOR, '.OrderHistory_listItem li[data-order-id="{order_id}"]')