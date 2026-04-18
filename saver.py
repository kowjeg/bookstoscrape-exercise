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


def save_to_excel(books: list[dict], filename: str = EXCEL_FILE):
    if not books:
        logger.warning('No books to save')
        return
    df = pd.DataFrame(books)

    df = df.rename(columns={'title': 'Название', 'price': 'Цена', 'rating': 'Рейтинг'})


    stats = df.groupby('Рейтинг').agg(
        Количество=('Рейтинг', 'count'),
        Средняя_цена=('Цена', 'mean'),
        Мин_цена=('Цена', 'min'),
        Макс_цена=('Цена', 'max')
    ).reset_index()


    for col in ['Средняя цена', 'Мин цена', 'Макс цена']:
        stats[col] = stats[col].round(2)


    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Все книги', index=False)
        stats.to_excel(writer, sheet_name='Статистика', index=False)

    logger.info(f'В экселе сохранено: {len(books)} в файл: {filename}')

