import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (NoSuchDriverException, TimeoutException)
from config import RATING_MAP

logger = logging.getLogger(__name__)


def parse_book_card(card: WebElement) -> dict | None:
    title_element = card.find_element(By.CSS_SELECTOR, '.product_pod h3 a')
    title = title_element.get_attribute('title')



    price_text = card.find_element(By.CSS_SELECTOR, '.price_color').text

    price = float(price_text.replace('£', ''))