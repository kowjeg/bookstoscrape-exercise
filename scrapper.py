import logging
import statistics

from collections import Counter
from selenium.webdriver.support.ui import WebDriverWait

from config import START_URL, TIMEOUT, MAX_PAGES
from driver_setup import create_driver
from parser import parse_page, go_next_page
from saver import save_to_csv, save_to_excel


logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
logger = logging.getLogger(__name__)


def collect_books():
    driver = create_driver()
    wait = WebDriverWait(driver, TIMEOUT)

    all_books = []
    page_num = 1
    try:
        driver.get(START_URL)
        logger.info(f'Страница {page_num}')
        logger.info('-'*50)

        while page_num < MAX_PAGES:
            logger.info(f'Страница {page_num}')

            books_on_page = parse_page(driver, wait)
            all_books.extend(books_on_page)

            logger.info(f'Найдено книг {len(books_on_page)}, всего книг {len(all_books)}')

            if not go_next_page(driver, wait):
                logger.info('Нет кнопки продолжить')
                break

            page_num += 1
            logger.info('-'*50)
    finally:
        save_to_csv(all_books)
        save_to_excel(all_books)
        driver.quit()


if __name__ == '__main__':
    collect_books()
