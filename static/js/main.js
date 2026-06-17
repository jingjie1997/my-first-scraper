async function startScrape() {
    const btn = document.getElementById('scrape-btn')
    const status = document.getElementById('status')

    btn.disabled = true
    status.textContent = '爬取中，請稍候...'

    const response = await fetch('/scrape')
    const books = await response.json()

    const tbody = document.getElementById('table-body')
    tbody.innerHTML = ''
    books.forEach((book, index) => {
        tbody.innerHTML += `
            <tr>
                <td>${index + 1}</td>
                <td>${book.title}</td>
                <td>${book.price}</td>
            </tr>`
    })

    document.getElementById('result-table').style.display = 'table'
    document.getElementById('download-btn').style.display = 'inline'
    status.textContent = `爬取完成！共 ${books.length} 本書`
    btn.disabled = false
}

function downloadCSV() {
    window.location.href = '/download'
}