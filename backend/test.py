from scraper.amazon_scraper import AmazonScraper

url = "https://www.amazon.in/..."

scraper = AmazonScraper()

html = scraper.scrape(url)

print(html[:500])