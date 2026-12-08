import requests
from bs4 import BeautifulSoup


URL = "https://quotes.toscrape.com/"

# 1. Die Webseite abrufen.
# Anders als bei einer API bekommen wir hier HTML statt JSON zurück.
response = requests.get(URL, timeout=10)
response.raise_for_status()

# 2. Beautiful Soup liest den HTML-Text ein und macht ihn durchsuchbar.
# "html.parser" ist der Parser, der die einzelnen HTML-Elemente erkennt.
soup = BeautifulSoup(response.text, "html.parser")

# 3. Mit CSS-Selektoren suchen wir im HTML.
# Der Punkt bedeutet "Klasse": .quote findet alle Elemente mit class="quote".
# select() liefert eine Liste mit allen Treffern.
quote_cards = soup.select(".quote")
quotes = []

# 4. Jede Karte einzeln untersuchen.
# card steht in jedem Durchlauf für genau ein gefundenes Zitat-Element.
for card in quote_cards:
    # select_one() sucht nur innerhalb der aktuellen Karte.
    # .text liest den sichtbaren Text, .strip() entfernt Leerzeichen am Rand.
    text = card.select_one(".text").text.strip()
    author = card.select_one(".author").text.strip()

    # 5. Aus den gefundenen Texten werden normale Python-Daten.
    quote = {
        "text": text,
        "author": author,
    }
    quotes.append(quote)

# Ab hier brauchen wir Beautiful Soup nicht mehr:
# Wir arbeiten wie gewohnt mit einer Liste aus Dictionaries weiter.
print(f"Gefunden: {len(quotes)} Zitate\n")

for quote in quotes:
    print(f"{quote['text']} – {quote['author']}")
