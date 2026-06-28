import requests
from bs4 import BeautifulSoup
import json
import csv

def scrape_quotes():
    url = 'http://quotes.toscrape.com/'
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Gagal mengambil halaman web. Status code: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    quotes_data = []

    quotes = soup.find_all('div', class_='quote')

    for quote in quotes:
        text = quote.find('span', class_='text').text.strip('“”')
        author = quote.find('small', class_='author').text

        quotes_data.append({
            'text': text,
            'author': author
        })

    with open('data.json', 'w', encoding='utf-8') as json_file:
        json.dump(quotes_data, json_file, ensure_ascii=False, indent=4)
    print("Data berhasil disimpan ke data.json")

    with open('data.csv', 'w', newline='', encoding='utf-8') as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=['text', 'author'])
        writer.writeheader()
        writer.writerows(quotes_data)
    print("Data berhasil disimpan ke data.csv")

if __name__ == '__main__':
    scrape_quotes()