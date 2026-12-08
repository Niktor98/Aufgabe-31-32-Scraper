# Web scraping with Beautiful Soup

## Today

- understand what web scraping is
- download HTML with `requests`
- find elements with Beautiful Soup
- collect website data in Python dictionaries
- build your own small project with the data you collect

## Recap

- `requests.get(url)` fetches data from the internet
- with an API, we used `response.json()` to turn the response into lists and dictionaries
- HTML is a structured text document made up of nested elements

## What you will learn

- Find the HTML elements you need using Beautiful Soup and CSS selectors
- Read text and attributes from the elements you find
- Use `json.dump()` to save the collected data to a JSON file if needed. [Python documentation for `json.dump()`](https://docs.python.org/3/library/json.html#json.dump)

## Why web scraping, and how does it work?

- Web scraping can help when a website has no API.
- Websites often publish information directly on the page.
- When we scrape a page, we look for specific information in its HTML document.
- Beautiful Soup helps us find HTML elements and read their contents.
- We fetch the page with `requests` and pass the HTML to Beautiful Soup.
- Beautiful Soup turns the HTML into a tree of nested elements.
- We can search that structure with familiar CSS selectors.

Find more CSS selector examples in the [Beautiful Soup documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/#css-selectors-through-the-css-property).

```text
Website -> requests -> HTML text -> Beautiful Soup -> Python data
```

We only use websites created specifically for scraping practice.

- [Quotes to Scrape](https://quotes.toscrape.com/) for the example
- [Books to Scrape](https://books.toscrape.com/) for the project

Always follow the site's terms of use and its `robots.txt` rules when scraping other websites.

## Setup

Run these commands from the lab folder.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Read HTML from the response

```python
response = requests.get(url, timeout=10)
response.raise_for_status()

html = response.text
soup = BeautifulSoup(html, "html.parser")
```

- `response.text` contains the HTML text of the web page.
- `BeautifulSoup(..., "html.parser")` parses the HTML structure.
- You can then search `soup` for elements.

The [Requests quickstart on `response.text`](https://requests.readthedocs.io/en/latest/user/quickstart/#response-content) shows how `requests` provides a response body as text.

## Find elements

Suppose a web page contains this HTML.

```html
<div class="quote">
    <span class="text">An example quote</span>
    <small class="author">Ada Lovelace</small>
</div>
```

This code finds the quote and author.

```python
quote_cards = soup.select(".quote")

for card in quote_cards:
    text = card.select_one(".text").text.strip()
    author = card.select_one(".author").text.strip()
```

- `.select(".quote")` finds all elements with the class `quote`.
- `.select_one(".text")` finds the first matching element.
- `.text` reads the element's text.
- `.strip()` removes whitespace at the beginning and end.
- `element["title"]` reads an HTML attribute.

## Example

We collect quotes and authors in a list of dictionaries.

```bash
python3 live/01-quotes.py
```

After running the example, look at the code.

- Where does the script fetch the HTML?
- Which selector finds an entire quote card?
- Why do we look for the quote text and author within each card?
- Where is the dictionary created?

## Project

Apply the same approach to another website. First collect book titles and
prices. Then decide what question your program should answer using that data.

- [German task](./project/task-de.md)
- [English task](./project/task-en.md)
- [Beautiful Soup cheat sheet](./CHEATSHEET-EN.md)
