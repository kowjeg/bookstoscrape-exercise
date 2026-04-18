import logging
from selenium.webdriver.support.ui import WebDriverWait

from config import START_URL, TIMEOUT
from driver_setup import create_driver


logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
logger = logging.getLogger(__name__)


def main():
    driver = create_driver()
    try:
        driver.get(START_URL)
        wait = WebDriverWait(driver, TIMEOUT)



    finally:
        driver.quit()


if __name__ == '__main__':
    main()
