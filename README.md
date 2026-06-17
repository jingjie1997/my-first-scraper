# 📚 Books Scraper

一個使用 Python 爬取 [Books to Scrape](http://books.toscrape.com/) 網站的書籍資料爬蟲，附有網頁介面可即時瀏覽爬取結果。

---

## ✨ 功能特色

- 自動爬取 [books.toscrape.com](http://books.toscrape.com/) 所有頁面的書籍資料
- 擷取每本書的 **書名** 與 **價格**
- 支援多頁爬取，並自動偵測最後一頁
- 內建請求間隔（1.5 秒），避免對伺服器造成負擔
- 提供 **網頁介面**，可即時瀏覽爬取結果

---

## 🛠️ 使用技術

| 類別 | 技術 |
|------|------|
| 語言 | Python 3 |
| 爬蟲 | Requests、BeautifulSoup4 |
| 後端 | Flask |
| 前端 | HTML、CSS、JavaScript |

---

## 📁 專案結構

```
MY_FIRST_SCRAPER/
├── scraper.py          # 爬蟲核心邏輯
├── app.py              # Flask 後端伺服器
├── templates/
│   └── index.html      # 網頁介面
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── requirements.txt    # 相依套件清單
└── README.md
```

---

## 🚀 如何執行

### 1. Clone 專案

```bash
git clone https://github.com/jingjie1997/my-first-scraper.git
cd my-first-scraper
```

### 2. 安裝相依套件

```bash
pip install -r requirements.txt
```

### 3. 啟動網頁介面

```bash
python app.py
```

### 4. 開啟瀏覽器

前往 [http://localhost:5000](http://localhost:5000)，即可透過網頁介面操作爬蟲。

---

## 📦 單獨執行爬蟲（不開網頁）

```python
from scraper import scrape_books

books = scrape_books(max_pages=5)
for book in books:
    print(book['title'], book['price'])
```

---

## ⚠️ 注意事項

- 本專案僅供學習用途，目標網站 [books.toscrape.com](http://books.toscrape.com/) 為爬蟲練習專用網站
- 程式內建請求間隔，請勿任意縮短以避免對伺服器造成負擔

---

## 👤 作者

https://github.com/jingjie1997
