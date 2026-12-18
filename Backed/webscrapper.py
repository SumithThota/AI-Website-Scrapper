import requests as rs 
url = "https://books.toscrape.com/"
def scrape_site(url):
    response = rs.get(url)

    response.raise_for_status()

    return response.text
