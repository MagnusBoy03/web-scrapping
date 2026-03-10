import matplotlib.pyplot as plt
import pandas as pd
import requests
from bs4 import BeautifulSoup

base_url = "https://quotes.toscrape.com/page/{}/"

all_data = []

for page in range(1, 11):
    url = base_url.format(page)
    res = requests.get(url)

    if res.status_code != 200:
        print(f"Page {page} failed with status {res.status_code}")
        continue

    soup = BeautifulSoup(res.text, "html.parser")

    print(soup.title.text)

    quotes = soup.find_all("div", class_="quote")

    for quote in quotes:
        quote_text = quote.find("span", class_="text").get_text(strip=True)
        author = quote.find("small", class_="author").get_text(strip=True)

        tags = [tag.get_text(strip=True) for tag in quote.find_all("a", class_="tag")]

        quote_length = len(quote_text)
        tag_count = len(tags)

        for tag in tags:
            all_data.append([quote_text, author, tag, quote_length, tag_count])

df = pd.DataFrame(all_data, columns=["Quote", "Author", "Tag", "Quote_len", "Tag_count"])

print("Total rows:", len(df))
print(df.head())

df.to_csv("quotes_dataset.csv", index=False, encoding="utf-8-sig")
print("CSV file saved successfully!")

print(df.describe())
print("Median Quote Length:", df["Quote_len"].median())
print("Median Tag Count:", df["Tag_count"].median())
print("Mode Quote Length:", df["Quote_len"].mode()[0])
print("Mode Tag Count:", df["Tag_count"].mode()[0])
print("Quote Length Std Dev:", df["Quote_len"].std())
print("Tag Count Std Dev:", df["Tag_count"].std())

print("Missing values per column:")
print(df.isnull().sum())

plt.figure()
plt.boxplot(df["Quote_len"])
plt.title("Box Plot of Quote Lengths")
plt.ylabel("Characters in Quote")
plt.show()

plt.figure()
df["Tag"].value_counts().head(15).plot(kind="bar")
plt.title("Top 15 Most Common Tags")
plt.xlabel("Tag")
plt.ylabel("Count")
plt.show()

plt.figure()
plt.scatter(df["Tag_count"], df["Quote_len"])
plt.title("Quote Length vs Tag Count")
plt.xlabel("Tag Count")
plt.ylabel("Quote Length")
plt.show()
