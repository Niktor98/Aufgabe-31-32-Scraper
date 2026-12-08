# Beautiful Soup Cheat Sheet

## The basic pattern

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
URL -> requests -> HTML text -> Beautiful Soup -> selected elements
```

## Load a website

```python
response = requests.get(url, timeout=10)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")
```

- `requests.get()` downloads the website
- `raise_for_status()` turns a failed request into an error
- `response.text` contains the HTML
- `BeautifulSoup(...)` makes the HTML searchable

## Useful CSS selectors

| Selector | Finds |
| --- | --- |
| `"p"` | all `<p>` elements |
| `".quote"` | elements with `class="quote"` |
| `"#main"` | the element with `id="main"` |
| `"h3 a"` | links inside an `<h3>` |
| `"article.book"` | `<article>` elements with class `book` |

Use the browser's developer tools to discover the correct selector.

## Find one or several matches

```python
cards = soup.select(".quote")       # list containing all matches
heading = soup.select_one("h1")     # first match or None
```

- `select()` always returns a list
- `select_one()` returns one element or `None`

## Search inside an element

```python
for card in soup.select(".quote"):
    text_element = card.select_one(".text")
    author_element = card.select_one(".author")
```

This search starts inside `card`, not on the complete page. The text and author
from the same card therefore stay together.

## Read text and attributes

```python
text = element.text.strip()
title = link["title"]
address = link["href"]
```

- `.text` reads the visible text
- `.strip()` removes surrounding whitespace and line breaks
- `element["name"]` reads an HTML attribute

## Handle a missing element

```python
price_element = card.select_one(".price")

if price_element is not None:
    price_text = price_element.text.strip()
else:
    price_text = "No price"
```

This prevents an error when a selector does not find anything in a card.

## Build Python data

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

After scraping, you continue with normal lists, dictionaries, strings, and
numbers.

## Useful while experimenting

```python
print(soup.title)
print(len(soup.select(".quote")))
print(soup.select_one(".quote"))
```

- zero matches: check the selector and spelling
- `AttributeError`: `select_one()` probably returned `None`
- wrong text: limit the search to the current card
- broken special characters: try `response.encoding = "utf-8"`
