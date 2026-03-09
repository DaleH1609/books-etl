def clean_book(book):
    try:
        return {
            "title": book["title"].strip(),
            "price": round(float(book["price"]), 2),
            "rating": int(book["rating"]),
            "category": book.get("category", "General").strip(),
            "availability": book["availability"].strip()
        }
    except Exception as e:
        print(f"Error cleaning book: {e}")
        return None