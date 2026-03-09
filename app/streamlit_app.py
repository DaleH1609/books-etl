import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'etl'))
from db_connection import get_engine

engine = get_engine()

st.set_page_config(
    page_title="Books Dashboard",
    page_icon="📚",
    layout="wide"
)

@st.cache_data
def load_books():
    with engine.connect() as conn:
        return pd.read_sql("SELECT * FROM books", conn)

@st.cache_data
def load_logs():
    with engine.connect() as conn:
        return pd.read_sql("SELECT * FROM scrape_logs", conn)

df = load_books()
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
logs = load_logs()

st.title("📚 Books Dashboard")
st.markdown("Data scraped from books.toscrape.com via Kafka ETL pipeline")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Books", len(df))
col2.metric("Categories", df["category"].nunique())
col3.metric("Avg Price", f"£{df['price'].mean():.2f}")
col4.metric("Avg Rating", f"{df['rating'].mean():.1f} ⭐")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Books by Rating")
    rating_counts = df["rating"].value_counts().sort_index()
    fig = px.bar(
        x=rating_counts.index,
        y=rating_counts.values,
        labels={"x": "Rating", "y": "Number of Books"},
        color=rating_counts.values,
        color_continuous_scale="blues"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Price Distribution")
    fig = px.histogram(
        df, x="price", nbins=20,
        labels={"price": "Price (£)", "count": "Number of Books"},
        color_discrete_sequence=["#636EFA"]
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Average Price by Rating")
avg_price = df.groupby("rating")["price"].mean().reset_index()
fig = px.bar(
    avg_price, x="rating", y="price",
    labels={"rating": "Rating", "price": "Average Price (£)"},
    color="price",
    color_continuous_scale="blues"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Top 10 Most Expensive Books")
top10 = df.nlargest(10, "price")[["title", "price", "rating"]]
fig = px.bar(
    top10, x="price", y="title",
    orientation="h",
    labels={"price": "Price (£)", "title": "Book Title"},
    color="price",
    color_continuous_scale="blues"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("📋 Raw Data")
st.dataframe(df, use_container_width=True)

st.markdown("---")
st.subheader("🔁 Scrape Logs")
st.dataframe(logs, use_container_width=True)