import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

print("Website Title:")
print(soup.title.text)

print("\nQuotes and Authors:\n")

quotes = soup.find_all("div", class_="quote")

for q in quotes:
    text = q.find("span", class_="text").text
    author = q.find("small", class_="author").text

    print("Quote:", text)
    print("Author:", author)
    print("-" * 40)
