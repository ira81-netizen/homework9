import requests
from bs4 import BeautifulSoup

response = requests.get('https://books.toscrape.com/')
soup = BeautifulSoup(response.text, features= "html.parser")
soup_list = [a['title'] for a in soup.select('h3 a')]

print(soup_list)