import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("article", class_="product_pod")

data = []

for product in products:
    name = product.h3.a["title"]
    price = product.find("p", class_="price_color").text

    data.append([name, price])

df = pd.DataFrame(data, columns=["Book Name", "Price"])

df.to_csv("books_dataset.csv", index=False, encoding="utf-8-sig")

print(df.head())
print("CSV Created Successfully")