import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"

response = requests.get(URL, timeout=10)
response.raise_for_status()
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")

print("Verbundene Webseite:", soup.title.text.strip())

book_cards = soup.select(".product_pod")

# Mein Programm soll die Buchpreise analysieren.
# Dafür verarbeite ich die Titel und Preise aller gefundenen Bücher.
# Das Ergebnis erkenne ich am Durchschnittspreis sowie am günstigsten und teuersten Buch.

books = []

for card in book_cards:
    title = card.select_one("h3 a")["title"]
    price_text = card.select_one(".price_color").text.strip()
    price = float(price_text.replace("£", ""))

    books.append({
        "title": title,
        "price": price
    })

print("Gesammelte Bücher:", len(books))

for book in books[:5]:
    print(book["title"], "-", book["price"], "£")

print("Anzahl der Bücher:", len(book_cards))

total_price = 0
cheapest = books[0]
most_expensive = books[0]

for book in books:
    total_price += book["price"]

    if book["price"] < cheapest["price"]:
        cheapest = book

    if book["price"] > most_expensive["price"]:
        most_expensive = book

average_price = total_price / len(books)

print("Durchschnittspreis:", round(average_price, 2), "£")
print("Günstigstes Buch:", cheapest["title"], "-", cheapest["price"], "£")
print("Teuerstes Buch:", most_expensive["title"], "-", most_expensive["price"], "£")