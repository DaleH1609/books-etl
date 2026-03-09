import json
import os
from kafka import KafkaConsumer
from dotenv import load_dotenv
from transform import clean_book
from load import save_book, log_scrape

load_dotenv()

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC")

def consume_books():
    consumer = KafkaConsumer(
        KAFKA_TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_deserializer=lambda v: json.loads(v.decode("utf-8")),
        auto_offset_reset="earliest",
        enable_auto_commit=True,
        group_id="books-consumer-group"
    )

    print(f"Listening to Kafka topic: {KAFKA_TOPIC}")
    books_saved = 0

    for message in consumer:
        book = message.value
        print(f"Received: {book['title']}")

        cleaned = clean_book(book)
        if cleaned:
            save_book(cleaned)
            books_saved += 1
            print(f"Saved to DB: {cleaned['title']}")

    log_scrape(books_saved, "success", "Pipeline completed")

if __name__ == "__main__":
    consume_books()