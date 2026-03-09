## Books ETL Pipeline

A end-to-end data engineering project built to understand real-world 
ETL concepts including web scraping, stream processing and data visualisation.

## Architecture

Scraper → Kafka → Consumer → PostgreSQL → Streamlit

## Tech Stack

- **Web Scraping** — Python, Requests, BeautifulSoup
- **Stream Processing** — Apache Kafka, Zookeeper
- **Database** — PostgreSQL (Dockerised)
- **ETL** — Pandas, SQLAlchemy
- **Dashboard** — Streamlit, Plotly
- **Infrastructure** — Docker, Docker Compose
- **Version Control** — Git, GitHub

## What I learned

- How to scrape paginated websites using BeautifulSoup
- How Apache Kafka works as a message broker between a producer and consumer
- How to decouple a data pipeline using the producer/consumer pattern
- How to containerise services using Docker and Docker Compose
- How to load and transform data into PostgreSQL using SQLAlchemy
- How to build an interactive data dashboard using Streamlit and Plotly
- How to manage a project professionally using Git Flow branching strategy

## How to run it

1. Clone the repo
2. Copy `.env.example` to `.env` and fill in your credentials
3. Run `docker-compose up -d`
4. Run `python etl/pipeline.py`
5. Run `python3 -m streamlit run app/streamlit_app.py`