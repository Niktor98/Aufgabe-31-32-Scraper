# Book Data Lab

## Ziel

Du sammelst echte Daten aus einer Übungswebseite. Danach entscheidest du
selbst, was dein Programm mit diesen Daten machen soll.

Es gibt kein fertiges Projekt, das du nur ergänzt. Der kleine Starter stellt
lediglich die Verbindung zur Webseite her.

## Start

Vom Ordner `python-scraping-lab` aus:

```bash
source .venv/bin/activate
python3 project/starter.py
```

Die Ausgabe sollte den Seitentitel von
[Books to Scrape](https://books.toscrape.com/) zeigen.

Die Zeile `response.encoding = "utf-8"` sorgt dafür, dass das Pfundzeichen im
Preis korrekt gelesen wird.

## 1. Untersuche die Webseite

- Öffne Books to Scrape im Browser.
- Öffne die Entwicklerwerkzeuge und untersuche eine Buchkarte.
- Finde heraus, welche HTML-Elemente eine komplette Karte, den Titel und den
  Preis beschreiben.
- Probiere deine Selektoren zunächst mit `print()` aus.

## 2. Sammle die Bücher

Dein gemeinsamer Kern:

- finde alle Buchkarten
- durchlaufe sie mit einem `for`-Loop
- lies Titel und Preis aus jeder Karte
- entferne das Pfundzeichen und wandle den Preis in `float` um
- speichere jedes Buch als Dictionary in einer Liste

Ein Buch soll am Ende ungefähr so aussehen:

```python
{
    "title": "A Light in the Attic",
    "price": 51.77,
}
```

Gib aus, wie viele Bücher du gefunden hast. Zeige außerdem einige deiner
Bücher lesbar im Terminal.

## 3. Entwickle deine Projektidee

Schreibe vor dem Weiterbauen drei kurze Sätze als Kommentare in deine Datei:

```python
# Mein Programm soll ...
# Dafür verarbeite ich ...
# Das Ergebnis erkenne ich an ...
```

Dein Programm soll mindestens eine eigene Verarbeitung der Bücherdaten
enthalten. Mögliche Richtungen:

- Bücher bis zu einem eingegebenen Budget finden
- das günstigste oder teuerste Buch anzeigen
- die Bücher nach Preis oder Titel sortieren
- nach einem Wort im Titel suchen
- den Durchschnittspreis berechnen
- ein zufälliges Buch empfehlen

Du kannst eine dieser Ideen verwenden, mehrere verbinden oder eine eigene Idee
entwickeln. Die Ausgabe im Terminal reicht aus.

## Empfehlung: Ergebnis als JSON speichern

Wenn dein Projekt im Terminal funktioniert, kannst du das Ergebnis speichern:

```python
import json
from pathlib import Path

output_path = Path(__file__).parent / "books.json"

with output_path.open("w", encoding="utf-8") as json_file:
    json.dump(books, json_file, indent=4, ensure_ascii=False)
```

Entscheide selbst, ob du alle Bücher oder nur dein Ergebnis speicherst.

## Fertig, wenn

- dein Programm Daten live von Books to Scrape lädt
- mehrere Bücher in einer Liste aus Dictionaries liegen
- jedes Buch mindestens Titel und Preis besitzt
- Preise als Zahlen gespeichert sind
- dein Programm eine eigene Frage an die Daten beantwortet
- das Ergebnis für andere verständlich ausgegeben wird

## Wenn du weiterbauen willst

- lies zusätzlich die Bewertung eines Buches aus
- verbinde Benutzereingabe, Filter und Sortierung
- folge dem Link zur zweiten Seite
- teile einen längeren Ablauf in eigene Funktionen auf

<details>
<summary>Hinweis 1: Buchkarten</summary>

Alle Karten besitzen die Klasse `.product_pod`.

</details>

<details>
<summary>Hinweis 2: Titel und Preis</summary>

Der Link unter `h3 a` besitzt das Attribut `title`. Der Preis steht in einem
Element mit der Klasse `.price_color`.

</details>

<details>
<summary>Hinweis 3: Preis umwandeln</summary>

Lies zuerst den Text. Entferne danach mit `.replace("£", "")` das
Pfundzeichen und verwende `float()`.

</details>
