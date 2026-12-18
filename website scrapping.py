import requests
from bs4 import BeautifulSoup

def scrape_website(url):
    response =requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')

    # Example: Scrape all headings (h2) from the page
    headings = soup.find_all('h2')
    for heading in headings:
        print(heading.text)

# Example usage
scrape_website("https://example.com")
