from flask import Flask, render_template, jsonify, Response
from scraper import scrape_books
import csv
import io

app = Flask(__name__)

scraped_data = []  # 暫存爬到的資料

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/scrape')
def scrape():
    global scraped_data
    scraped_data = scrape_books(max_pages=5)  # 爬前 5 頁
    return jsonify(scraped_data)

@app.route('/download')
def download():
    global scraped_data
    # 產生 CSV 內容
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=['title', 'price'])
    writer.writeheader()
    writer.writerows(scraped_data)

    # 回傳 CSV 檔案給瀏覽器下載
    return Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=books.csv'}
    )

if __name__ == '__main__':
    app.run(debug=True)