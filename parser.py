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

    price = float(price_text.replace('£', '').strip())

    rating_element = card.find_element(By.CSS_SELECTOR, 'p.star-rating')
    rating_classes = rating_element.get_attribute('class').split()
    rating_word = rating_classes[-1] if len(rating_classes) > 1 else 'One'
    rating = RATING_MAP.get(rating_word, 1)


    result = {
        'title': title,
        'price': price,
        'rating': rating
    }

    return result


def parse_page(driver, wait : WebDriverWait) -> list[dict]:
    cards = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'article.product_pod')))

    logger.info(f'Найдено карточек {len(cards)}')

    books = []

    for card in cards:
        book = parse_book_card(card)
        if book:
            books.append(book)

    return books


def go_next_page(driver, wait: WebDriverWait) -> bool:
    try:
        next_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'li.next a')))

        url_before = driver.current_url
        next_button.click()

        wait.until(EC.url_changes(url_before))

        wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'article.product_pod')))
        return True
    except TimeoutException:
        return False






