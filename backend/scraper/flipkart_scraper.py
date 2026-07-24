from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import json


class FlipkartScraper:

    # -----------------------------
    # Fetch HTML using Playwright
    # -----------------------------
    def fetch_html(self, url):

        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=False,
                slow_mo=200
            )

            page = browser.new_page()

            try:
                page.goto(
                    url,
                    wait_until="domcontentloaded",
                    timeout=60000
                )
            except Exception as e:
                print("Page Load Error:", e)

            # Wait for page to render
            page.wait_for_timeout(5000)

            # Close login popup if it appears
            try:
                page.locator("button._2KpZ6l._2doB4z").click(timeout=3000)
                print("Login popup closed")
            except:
                print("No login popup")

            # Open All Reviews page if available
            try:
                page.get_by_text("All Reviews").click(timeout=5000)
                page.wait_for_timeout(5000)
                print("Reviews page opened")
            except:
                print("Review button not found")

            html = page.content()

            # Save HTML files for debugging
            with open("flipkart.html", "w", encoding="utf-8") as f:
                f.write(html)

            with open("reviews.html", "w", encoding="utf-8") as f:
                f.write(html)

            browser.close()

        return html

    # -----------------------------
    # Extract Product JSON
    # -----------------------------
    def parse_json_ld(self, soup):

        scripts = soup.find_all("script", type="application/ld+json")

        for script in scripts:

            try:
                data = json.loads(script.string)

                if isinstance(data, list):

                    for item in data:

                        if item.get("@type") == "Product":
                            return item

                elif isinstance(data, dict):

                    if data.get("@type") == "Product":
                        return data

            except Exception:
                continue

        return {}

    # -----------------------------
    # Product Name
    # -----------------------------
    def parse_product_name(self, product):
        return product.get("name", "Not Found")

    # -----------------------------
    # Brand
    # -----------------------------
    def parse_brand(self, product):

        brand = product.get("brand")

        if isinstance(brand, dict):
            return brand.get("name", "Not Found")

        return brand if brand else "Not Found"

    # -----------------------------
    # Price
    # -----------------------------
    def parse_price(self, product):

        offers = product.get("offers", {})

        if isinstance(offers, dict):
            return offers.get("price", 0)

        return 0

    # -----------------------------
    # Rating
    # -----------------------------
    def parse_rating(self, product):

        rating = product.get("aggregateRating", {})

        if isinstance(rating, dict):
            return rating.get("ratingValue", 0)

        return 0

    # -----------------------------
    # Total Ratings
    # -----------------------------
    def parse_total_ratings(self, product):

        rating = product.get("aggregateRating", {})

        if isinstance(rating, dict):
            return rating.get("ratingCount", 0)

        return 0

    # -----------------------------
    # Review Count
    # -----------------------------
    def parse_review_count(self, product):

        rating = product.get("aggregateRating", {})

        if isinstance(rating, dict):
            return rating.get("reviewCount", 0)

        return 0

    # -----------------------------
    # Image
    # -----------------------------
    def parse_image(self, product):

        image = product.get("image")

        if isinstance(image, list):
            return image[0]

        return image if image else ""

    # -----------------------------
    # Reviews
    # -----------------------------
    def parse_reviews(self, product):

        review_list = []

        reviews = product.get("review", [])

        if not isinstance(reviews, list):
            reviews = [reviews]

        for review in reviews:

            review_list.append({

                "reviewer":
                    review.get("author", {}).get("name", "Unknown"),

                "rating":
                    review.get("reviewRating", {}).get("ratingValue", 0),

                "title":
                    review.get("name", ""),

                "review":
                    review.get("reviewBody", ""),

                "date":
                    review.get("datePublished", "")

            })

        return review_list

    # -----------------------------
    # Main Scraper
    # -----------------------------
    def scrape(self, url):

        html = self.fetch_html(url)

        soup = BeautifulSoup(html, "html.parser")

        product = self.parse_json_ld(soup)

        return {

            "product_name": self.parse_product_name(product),

            "brand": self.parse_brand(product),

            "price": self.parse_price(product),

            "rating": self.parse_rating(product),

            "total_ratings": self.parse_total_ratings(product),

            "review_count": self.parse_review_count(product),

            "image": self.parse_image(product),

            "reviews": self.parse_reviews(product)

        }