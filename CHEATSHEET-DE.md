# Beautiful Soup Cheat Sheet

## Das Grundmuster

```python
import requests
from bs4 import BeautifulSoup


url = "https://quotes.toscrape.com/"

response = requests.get(url, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

for card in soup.select(".quote"):
    text = card.select_one(".text").text.strip()
    print(text)
```

```text
URL -> requests -> HTML-Text -> Beautiful Soup -> gefundene Elemente
```

## Webseite laden

```python
response = requests.get(url, timeout=10)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")
```

- `requests.get()` ruft die Webseite ab
- `raise_for_status()` meldet fehlgeschlagene Anfragen als Fehler
- `response.text` enthält das HTML
- `BeautifulSoup(...)` macht das HTML durchsuchbar

## Wichtige CSS-Selektoren

| Selektor | Findet |
| --- | --- |
| `"p"` | alle `<p>`-Elemente |
| `".quote"` | Elemente mit `class="quote"` |
| `"#main"` | das Element mit `id="main"` |
| `"h3 a"` | Links innerhalb eines `<h3>` |
| `"article.book"` | `<article>`-Elemente mit der Klasse `book` |

Den passenden Selektor findest du mit den Entwicklerwerkzeugen des Browsers.

## Einen oder mehrere Treffer finden

```python
cards = soup.select(".quote")       # Liste mit allen Treffern
heading = soup.select_one("h1")     # erster Treffer oder None
```

- `select()` liefert immer eine Liste
- `select_one()` liefert ein Element oder `None`

## Innerhalb eines Elements suchen

```python
for card in soup.select(".quote"):
    text_element = card.select_one(".text")
    author_element = card.select_one(".author")
```

Die Suche beginnt hier in `card`, nicht wieder auf der gesamten Seite. So
bleiben Text und Autor:in aus derselben Karte zusammen.

## Text und Attribute lesen

```python
text = element.text.strip()
title = link["title"]
address = link["href"]
```

- `.text` liest den sichtbaren Text
- `.strip()` entfernt Leerzeichen und Zeilenumbrüche am Rand
- `element["name"]` liest ein HTML-Attribut

## Fehlende Elemente abfangen

```python
price_element = card.select_one(".price")

if price_element is not None:
    price_text = price_element.text.strip()
else:
    price_text = "Kein Preis"
```

Das verhindert einen Fehler, wenn der Selektor auf einer Karte nichts findet.

## Python-Daten aufbauen

```python
books = []

for card in soup.select(".product_pod"):
    title = card.select_one("h3 a")["title"]
    price_text = card.select_one(".price_color").text.strip()
    price = float(price_text.replace("£", ""))

    books.append({
        "title": title,
        "price": price,
    })
```

Nach dem Scraping arbeitest du wieder mit normalen Listen, Dictionaries,
Strings und Zahlen.

## Beim Ausprobieren hilfreich

```python
print(soup.title)
print(len(soup.select(".quote")))
print(soup.select_one(".quote"))
```

- `0` Treffer: Selektor und Schreibweise prüfen
- `AttributeError`: `select_one()` hat wahrscheinlich `None` geliefert
- falscher Text: Suche auf die aktuelle Karte begrenzen
- Sonderzeichen falsch: `response.encoding = "utf-8"` ausprobieren
