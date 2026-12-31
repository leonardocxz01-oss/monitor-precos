import json
import requests
from bs4 import BeautifulSoup

# site feito para treinar scraping
URL = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"

r = requests.get(URL, timeout=30)
r.raise_for_status()

pagina = BeautifulSoup(r.content, "html.parser")
preco = pagina.select_one("p.price_color").text

with open("precos.json", "w", encoding="utf-8") as f:
    json.dump({"url": URL, "preco": preco}, f, ensure_ascii=False, indent=2)
