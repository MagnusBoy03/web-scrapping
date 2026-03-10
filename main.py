import matplotlib.pyplot as plt
import pandas as pd
import requests
from bs4 import BeautifulSoup

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

all_data = []

for page in range(1, 26):
    url = base_url.format(page)
    res = requests.get(url)

    if res.status_code != 200:
        print(f"Page {page} failed with status {res.status_code}")
        continue

    soup = BeautifulSoup(res.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]

        price_text = book.find("p", class_="price_color").text
        price = float(price_text.replace("Â£", "").replace("£", ""))

        rating_word = book.find("p", class_="star-rating")["class"][1]
        availability = book.find("p", class_="instock availability").text.strip()

        all_data.append([title, price, rating_word, availability])

df = pd.DataFrame(all_data, columns=["Title", "Price", "Rating", "Availability"])

rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating_num"] = df["Rating"].map(rating_map)

print("Total rows:", len(df))
print(df.head())

df.to_csv("books_dataset.csv", index=False)

print(df.describe())
print("Median Price:", df["Price"].median())
print("Median Rating:", df["Rating_num"].median())
print("Mode Price:", df["Price"].mode()[0])
print("Mode Rating:", df["Rating_num"].mode()[0])
print("Price Std Dev:", df["Price"].std())
print("Rating Std Dev:", df["Rating_num"].std())
print("Missing values per column:")
print(df.isnull().sum())

plt.figure()
plt.boxplot(df["Price"])
plt.title("Box Plot of Book Prices")
plt.ylabel("Price (£)")
plt.show()

plt.figure()
df["Rating_num"].value_counts().sort_index().plot(kind="bar")
plt.title("Distribution of Book Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.show()

plt.figure()
plt.scatter(df["Rating_num"], df["Price"])
plt.title("Price vs Rating")
plt.xlabel("Rating")
plt.ylabel("Price (£)")
plt.show()
