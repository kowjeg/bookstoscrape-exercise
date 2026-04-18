from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config import HEADLESS

def create_driver():
    options = Options()
    if HEADLESS:
        options.add_argument('--headless-new')

    options.add_experimental_option('excludeSwitches', ['enable-automation'])

    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36')


    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                              options=options)

    return driver

