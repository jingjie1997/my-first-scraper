import requests
from bs4 import BeautifulSoup
import time

def scrape_books(max_pages=5):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    all_books = []
    page = 1

    while page <= max_pages:
        url = f"http://books.toscrape.com/catalogue/page-{page}.html"
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            response.encoding = 'utf-8'
        except requests.exceptions.HTTPError:
            break
        except Exception as e:
            print(f"錯誤：{e}")
            break

        soup = BeautifulSoup(response.text, 'html.parser')
        books = soup.find_all('article', class_='product_pod')

        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text
            all_books.append({'title': title, 'price': price})

        next_button = soup.find('li', class_='next')
        if not next_button:
            break

        page += 1
        time.sleep(1.5)

    return all_books