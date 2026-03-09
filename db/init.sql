CREATE TABLE IF NOT EXISTS books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(500) NOT NULL,
    price DECIMAL(10, 2),
    rating VARCHAR(20),
    category VARCHAR(100),
    availability VARCHAR(50),
    scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS scrape_logs (
    id SERIAL PRIMARY KEY,
    scrape_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    books_scraped INTEGER,
    status VARCHAR(50),
    message TEXT
);