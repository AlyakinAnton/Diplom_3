from selenium.webdriver.common.by import By

class AccountPageLocators:

    ACCOUNT_PROFILE_LINK = (By.CSS_SELECTOR, "a[href='/account/profile']")
    ACCOUNT_HISTORY_LINK = (By.CSS_SELECTOR, "a[href='/account/history']")
    ACCOUNT_LOGOUT_BUTTON = (By.CSS_SELECTOR, "button[type='button'][data-test-id='logout']")
    ACCOUNT_DESCRIPTION_TEXT = (By.CSS_SELECTOR, "p[class^='Account_text']")
    REGISTRATION_BUTTON = (By.CSS_SELECTOR, "a[href='/auth/register']")