import csv
import logging
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from config import CSV_FILE, EXCEL_FILE


logger = logging.getLogger(__name__)


def save_to_csv(books: list[dict], filename: str = CSV_FILE):
    if not books:
        logger.warning('No books to save')
        return

    fieldnames = ['title', 'price', 'rating']

    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

    logger.info(f'csv сохранено{len(books)} книг -> {filename}')


