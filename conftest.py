import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.options import Options as ChromeOptions
from urls import Urls
import allure


@pytest.fixture(params=[webdriver.Firefox, webdriver.Chrome], ids=["Firefox", "Chrome"], scope="function")
def driver(request):
    driver_class = request.param
    if driver_class == webdriver.Chrome:
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=chrome_options)
    else:
        firefox_options = FirefoxOptions()
        firefox_options.add_argument("--width=1920")
        firefox_options.add_argument("--height=1080")
        driver = webdriver.Firefox(options=firefox_options)

    driver.get(Urls.base_url)
    yield driver
    driver.quit()