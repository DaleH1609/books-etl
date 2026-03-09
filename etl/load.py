from sqlalchemy import text
from db_connection import get_engine
from datetime import datetime

engine = get_engine()

def save_book(book):
    with engine.connect() as conn:
        conn.execute(text("""
            INSERT INTO books (title, price, rating, category, availability, scraped_at)
            VALUES (:title, :price, :rating, :category, :availability, :scraped_at)
        """), {
            **book,
            "scraped_at": datetime.utcnow()
        })
        conn.commit()

def log_scrape(books_scraped, status, message):
    with engine.connect() as conn:
        conn.execute(text("""
            INSERT INTO scrape_logs (scrape_time, books_scraped, status, message)
            VALUES (:scrape_time, :books_scraped, :status, :message)
        """), {
            "scrape_time": datetime.utcnow(),
            "books_scraped": books_scraped,
            "status": status,
            "message": message
        })
        conn.commit()