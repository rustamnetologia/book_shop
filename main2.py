import sqlalchemy as sq
from sqlalchemy.orm import sessionmaker
from models2 import create_tables, Publisher, Book, Shop, Stock, Sale
from models2 import Base
import json
from datetime import datetime

import os
from dotenv import load_dotenv

load_dotenv()  # загружаем переменные из .env

DSN = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
engine = sq.create_engine(DSN)

Session = sessionmaker(bind=engine)
session = Session()


def load_fixtures(session, file_path='fixtures/data.json'):
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    session.query(Stock).delete()
    session.query(Sale).delete()
    session.query(Book).delete()
    session.query(Publisher).delete()
    session.query(Shop).delete()
    session.commit()

    for item in data['publishers']:
        session.add(Publisher(**item))
    for item in data['books']:
        session.add(Book(**item))
    for item in data['shops']:
        session.add(Shop(**item))
    session.commit()

    for item in data['stocks']:
        session.add(Stock(**item))
    for item in data['sales']:
        item['date_sale'] = datetime.strptime(item['date_sale'], '%Y-%m-%d')
        session.add(Sale(**item))
    session.commit()

    print("✅ Данные успешно загружены!")


def get_sales_by_publisher(session, publisher_input):
    try:
        publisher_id = int(publisher_input)
        publisher = session.query(Publisher).filter(Publisher.id == publisher_id).first()
    except ValueError:
        publisher = session.query(Publisher).filter(Publisher.name == publisher_input).first()

    if not publisher:
        print(f"❌ Издатель '{publisher_input}' не найден.")
        return

    print(f"\n📚 Продажи книг издателя '{publisher.name}':")
    print("-" * 70)

    books = session.query(Book).filter(Book.publisher_id == publisher.id).all()
    if not books:
        print("📭 У этого издателя нет книг.")
        return

    found_sales = False
    for book in books:
        sales = session.query(Sale, Shop.name).join(Shop, Sale.shop_id == Shop.id).filter(Sale.book_id == book.id).all()
        for sale, shop_name in sales:
            found_sales = True
            date_str = sale.date_sale.strftime('%d-%m-%Y')
            print(f"{book.title} | {shop_name} | {sale.price} | {date_str}")

    if not found_sales:
        print(f"📭 Нет продаж книг издателя '{publisher.name}'.")


if __name__ == '__main__':
    create_tables(engine)
    print("✅ Подключение к БД успешно!")

    load_fixtures(session)

    publisher_input = input("Введите имя или ID издателя: ")
    get_sales_by_publisher(session, publisher_input)

    session.close()