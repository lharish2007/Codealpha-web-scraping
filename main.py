import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
url = "https://books.toscrape.com/"

# Get website data
response = requests.get(url)

# Read HTML
soup = BeautifulSoup(response.text, "html.parser")

# Store book details
books = []

for book in soup.select("article.product_pod"):

    title = book.h3.a["title"]
    price = book.select_one(".price_color").text
    availability = book.select_one(
        ".availability"
    ).text.strip()

    books.append({
        "Title": title,
        "Price": price,
        "Availability": availability
    })

# Convert into DataFrame
df = pd.DataFrame(books)

# Save as CSV
df.to_csv("books_data.csv", index=False)

print(df)
print("\nData scraped successfully!")