import requests
import json
import time
from bs4 import BeautifulSoup
from kafka import KafkaProducer
from dotenv import load_dotenv
import os

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC")
BASE_URL = "https://books.toscrape.com/catalogue/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

def get_rating(rating_class):
    ratings = {
        "One": 1, "Two": 2, "Three": 3,
        "Four": 4, "Five": 5
    }
    return ratings.get(rating_class, 0)

def scrape_books():
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )

    url = START_URL
    page = 1

    while url:
        print(f"Scraping page {page}...")
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.select("article.product_pod")

        for book in books:
            title = book.h3.a["title"]
            price = book.select_one(".price_color").text.strip().replace("£", "").replace("Â", "")
            rating_class = book.p["class"][1]
            rating = get_rating(rating_class)
            availability = book.select_one(".availability").text.strip()

            book_data = {
                "title": title,
                "price": float(price),
                "rating": rating,
                "category": "General",
                "availability": availability
            }

            producer.send(KAFKA_TOPIC, book_data)
            print(f"Sent to Kafka: {title}")

        # check for next page
        next_btn = soup.select_one("li.next a")
        if next_btn:
            url = BASE_URL + next_btn["href"]
            page += 1
            time.sleep(1)
        else:
            url = None

    producer.flush()
    print("All books sent to Kafka!")

if __name__ == "__main__":
    scrape_books()