import requests
from bs4 import BeautifulSoup


URL = "https://books.toscrape.com/"

response = requests.get(URL, timeout=10)
response.raise_for_status()
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")

print("Verbundene Webseite:", soup.title.text.strip())

# Ab hier beginnt dein eigenes Projekt.
