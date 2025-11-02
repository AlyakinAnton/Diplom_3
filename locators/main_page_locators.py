from selenium.webdriver.common.by import By

class MainPageLocators:
    BUTTON_CONSTRUCTOR = (By.XPATH, "//a[contains(@href,'/constructor')]")
    FEED_BUTTON = (By.XPATH, "//a[contains(@href,'/feed')]")
    INGREDIENT_CARD = (By.XPATH, "(//div[contains(@class,'constructor-element')])[1]")
    MODAL_DETAILS_TITLE = (By.XPATH, "//h2[contains(text(),'Детали ингредиента')]")
    CLOSE_MODAL_BUTTON = (By.XPATH, "//button[contains(@class,'modal-close-btn')]")
    COUNTER_FOR_INGREDIENTS = (By.XPATH, ".//div[contains(@class,'constructor-element')]//span[contains(@class,'counter')]")