# Webscraping mit Beautiful Soup

## heute

- verstehen, was Webscraping ist
- HTML mit `requests` laden
- Elemente mit Beautiful Soup finden
- Daten aus einer Webseite in Python-Dictionaries sammeln
- aus den gesammelten Daten ein eigenes kleines Projekt entwickeln

## Rückblick

- `requests.get(url)` ruft Daten aus dem Internet ab
- bei einer API konnten wir mit `response.json()` aus der erhaltenen Antwort Listen und Dictionaries erhalten
- HTML ist ein strukturiertes Textdokument, mit verschiedenen in einander verschachtelten Elementen


## Was du neu lernst

- Mit Beautiful Soup und CSS-Selektoren passende HTML-Elemente finden
- Texte und Attribute aus den gefundenen Elementen auslesen
- Gesammelte Daten bei Bedarf mit `json.dump()` als JSON-Datei speichern. [Python-Dokumentation zu `json.dump()`](https://docs.python.org/3/library/json.html#json.dump)


## Warum Webscraping und wie gehen wir vor?
- nicht immer gibt es ein passende API
- oft gibt es Informationen direkt auf einer Webseite
- beim Webscraping suchen wir bestimmte Informationen in diesem HTML-Dokument
- Beautiful Soup hilft uns, HTML-Elemente zu finden und auszulesen
- Beautiful Soup ruft die Webseite nicht selbst ab; dafür verwenden wir
  `requests`
- aus dem HTML entsteht eine Baumstruktur, in der Elemente ineinander liegen
- diese Struktur können wir mit bekannten CSS-Selektoren durchsuchen

Weitere CSS-Selektoren findet ihr in der [Beautiful-Soup-Dokumentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/#css-selectors-through-the-css-property).

```text
Webseite -> requests -> HTML-Text -> Beautiful Soup -> Python-Daten
```

Wir verwenden nur Webseiten, die ausdrücklich zum Üben von Webscraping
bereitgestellt wurden:

- [Quotes to Scrape](https://quotes.toscrape.com/) für unser Beispiel
- [Books to Scrape](https://books.toscrape.com/) für das Projekt

Bei anderen Webseiten müssen immer Nutzungsbedingungen und `robots.txt`
beachtet werden.


## Vorbereitung

Im Projekt-Ordner:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## HTML statt JSON

```python
response = requests.get(url, timeout=10)
response.raise_for_status()

html = response.text
soup = BeautifulSoup(html, "html.parser")
```

- `response.text` enthält den HTML-Text der Webseite
- `BeautifulSoup(..., "html.parser")` untersucht die HTML-Struktur
- `soup` können wir anschließend durchsuchen

Wie `requests` den Inhalt einer Antwort als Text bereitstellt, zeigt der [Requests-Quickstart zu `response.text`](https://requests.readthedocs.io/en/latest/user/quickstart/#response-content).

## Elemente finden

Angenommen, eine Webseite enthält:

```html
<div class="quote">
    <span class="text">Ein Beispielzitat</span>
    <small class="author">Ada Lovelace</small>
</div>
```

Dann können wir so danach suchen:

```python
quote_cards = soup.select(".quote")

for card in quote_cards:
    text = card.select_one(".text").text.strip()
    author = card.select_one(".author").text.strip()
```

- `.select(".quote")` findet alle Elemente mit der Klasse `quote`
- `.select_one(".text")` findet das erste passende Element
- `.text` liest den sichtbaren Text
- `.strip()` entfernt Leerzeichen am Anfang und Ende
- mit `element["title"]` könnte auch ein HTML-Attribut gelesen werden

## Beispiel

Wir sammeln Zitate und Autor:innen in einer Liste aus Dictionaries:

```bash
python3 live/01-quotes.py
```

Schaut danach:

- Wo wird das HTML geladen?
- Welcher Selektor findet eine komplette Zitatkarte?
- Warum suchen wir Text und Autor innerhalb der Karte?
- An welcher Stelle entsteht das Dictionary?


## Projekt

Im Projekt übertragt ihr das gelernte Muster auf eine andere Webseite. Ihr
sammelt zuerst Buchtitel und Preise. Danach entscheidet ihr selbst, welche
Frage euer Programm mit diesen Daten beantworten soll.

- [deutsche Aufgabe](./project/task-de.md)
- [English task](./project/task-en.md)
- [Beautiful-Soup-Cheat-Sheet](./CHEATSHEET-DE.md)


