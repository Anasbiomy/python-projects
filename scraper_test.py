import requests 
from bs4 import BeautifulSoup

respons = requests.get("https://books.toscrape.com/")

soup = BeautifulSoup(respons.text,"html.parser")

books = soup.find_all("article")


for book in books:
    title = book.h3.a["title"]
    rating = book.p["class"][1]
    print("Book titled: " + title + " has a rating of: " + rating + " stars")
