from scraper.amazon_scraper import AmazonScraper
from scraper.flipkart_scraper import FlipkartScraper

class ScraperFactory:

    @staticmethod
    def get_scraper(url):

        url = url.lower()

        if "amazon" in url:
            return AmazonScraper()

        elif "flipkart" in url:
            return FlipkartScraper()

        else:
            raise Exception("Unsupported Website")