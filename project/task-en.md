# Book Data Lab

## Goal

Collect real data from a practice website. Then decide what your program should
do with that data.

There is no finished application to complete. The small starter only connects
to the website.

## Start

From the `04-web-scraping-lab` directory:

```bash
source .venv/bin/activate
python3 project/starter.py
```

The output should show the title of
[Books to Scrape](https://books.toscrape.com/).

The line `response.encoding = "utf-8"` makes sure the pound symbol in each
price is decoded correctly.

## 1. Inspect the website

- Open Books to Scrape in your browser.
- Inspect one book card with the developer tools.
- Find the HTML elements for a complete card, its title, and its price.
- Try your selectors with `print()` first.

## 2. Collect the books

The shared core is small:

- find all book cards
- loop over them
- read the title and price from every card
- remove the pound symbol and convert the price to a float
- store every book as a dictionary in a list

One book should look similar to this:

```python
{
    "title": "A Light in the Attic",
    "price": 51.77,
}
```

Print the number of books you found and show some books in a readable format.

## 3. Develop your project idea

Write three short comments before continuing:

```python
# My program should ...
# It processes ...
# I know it works when ...
```

Your project needs at least one operation using the book data. You could filter
by a budget, find the cheapest book, sort the books, search titles, calculate
the average price, recommend a random book, or develop your own idea. Terminal
output is enough.

## Recommendation: save JSON

Once the terminal version works, you can save the result:

```python
import json
from pathlib import Path

output_path = Path(__file__).parent / "books.json"

with output_path.open("w", encoding="utf-8") as json_file:
    json.dump(books, json_file, indent=4, ensure_ascii=False)
```

Decide whether you want to save all books or only your result.

## Done when

- the program downloads live data from Books to Scrape
- several books are stored in a list of dictionaries
- every book has at least a title and price
- prices are numbers
- the program answers your own question about the data
- another person can understand the result

## Continue if you want

- extract ratings
- combine input, filtering, and sorting
- follow the link to the second page
- split a longer program into your own functions

<details>
<summary>Hint 1: book cards</summary>

All cards have the class `.product_pod`.

</details>

<details>
<summary>Hint 2: title and price</summary>

The link below `h3 a` has a `title` attribute. The price uses `.price_color`.

</details>

<details>
<summary>Hint 3: convert the price</summary>

Read the text, remove `£` with `.replace("£", "")`, and use `float()`.

</details>
