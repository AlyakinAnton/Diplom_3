from selenium.webdriver.common.by import By

class MainPageLocators:
    BUTTON_LOGIN_MAIN = (By.CSS_SELECTOR, 'button[data-test-id="login-button"]')
    PERSONAL_ACCOUNT_HEADER = (By.CSS_SELECTOR, 'a[data-test-id="personal-account-link"]')
    HEADER_FEED_LINK = (By.CSS_SELECTOR, 'a[data-test-id="feed-link"]')
    CONSTRUCTOR_PAGE_HEADER = (By.CSS_SELECTOR, 'h1[data-test-id="constructor-page-header"]')
    INGREDIENT_CARDS = (By.CSS_SELECTOR, '.constructor-element')
    PLACE_FOR_INGREDIENTS = (By.CSS_SELECTOR, '#basket-contents')
    BUTTON_MAKE_ORDER = (By.CSS_SELECTOR, 'button[data-test-id="make-order-button"]')
    ORDER_CONFIRMATION_NUMBER = (By.CSS_SELECTOR, '.order-number span')