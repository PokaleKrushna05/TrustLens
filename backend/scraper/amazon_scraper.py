from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup


class AmazonScraper:

    # -----------------------------
    # Fetch HTML using Playwright
    # -----------------------------
    def fetch_html(self, url):

        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=False
            )

            page = browser.new_page(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
            )

            page.goto(url, wait_until="domcontentloaded")

            # Wait until product title is visible
            page.wait_for_selector("#productTitle", timeout=10000)

            html = page.content()

            browser.close()

        return html

    # -----------------------------
    # Product Name
    # -----------------------------
    def parse_product_name(self, soup):

        product = soup.find("span", id="productTitle")

        if product:
            return product.text.strip()

        return None

    # -----------------------------
    # Price
    # -----------------------------
    def parse_price(self, soup):

        price = soup.find("span", class_="a-price-whole")

        if price:
            return price.text.strip()

        return None

    # -----------------------------
    # Original Price
    # -----------------------------
    def parse_original_price(self, soup):

        original = soup.find("span", class_="a-offscreen")

        if original:
            return original.text.strip()

        return None

    # -----------------------------
    # Rating
    # -----------------------------
    def parse_rating(self, soup):

        rating = soup.find("span", class_="a-icon-alt")

        if rating:
            return rating.text.strip()

        return None

    # -----------------------------
    # Total Ratings
    # -----------------------------
    def parse_total_ratings(self, soup):

        ratings = soup.find(
            "span",
            id="acrCustomerReviewText"
        )

        if ratings:
            return ratings.text.strip()

        return None

    # -----------------------------
    # Brand
    # -----------------------------
    def parse_brand(self, soup):

        brand = soup.find(id="bylineInfo")

        if brand:
            return brand.text.strip()

        return None

    # -----------------------------
    # Availability
    # -----------------------------
    def parse_availability(self, soup):

        stock = soup.find(id="availability")

        if stock:
            return stock.text.strip()

        return None

    # -----------------------------
    # Product Image
    # -----------------------------
    def parse_image(self, soup):

        image = soup.find("img", id="landingImage")

        if image:
            return image.get("src")

        return None

    # -----------------------------
    # Discount
    # -----------------------------
    def parse_discount(self, soup):

        discount = soup.find("span", class_="savingsPercentage")

        if discount:
            return discount.text.strip()

        return None

    # -----------------------------
    # Reviews (First Page)
    # -----------------------------
    def parse_reviews(self, soup):

        review_list = []

        reviews = soup.find_all("div", attrs={"data-hook": "review"})

        for review in reviews:

            reviewer = review.find("span", class_="a-profile-name")

            rating = review.find("i", attrs={"data-hook": "review-star-rating"})

            if rating is None:
                rating = review.find(
                    "i",
                    attrs={"data-hook": "cmps-review-star-rating"}
                )

            title = review.find("a", attrs={"data-hook": "review-title"})

            body = review.find("span", attrs={"data-hook": "review-body"})

            date = review.find(
                "span",
                attrs={"data-hook": "review-date"}
            )

            verified = review.find(
                "span",
                attrs={"data-hook": "avp-badge"}
            )

            helpful = review.find(
                "span",
                attrs={"data-hook": "helpful-vote-statement"}
            )

            review_list.append({

                "reviewer": reviewer.text.strip() if reviewer else None,

                "rating": rating.text.strip() if rating else None,

                "title": title.text.strip() if title else None,

                "review": body.text.strip() if body else None,

                "date": date.text.strip() if date else None,

                "verified_purchase": True if verified else False,

                "helpful_votes": helpful.text.strip() if helpful else "0"

            })

        return review_list

    # -----------------------------
    # Main Scraper
    # -----------------------------
    def scrape(self, url):

        html = self.fetch_html(url)

        soup = BeautifulSoup(html, "html.parser")

        return {

            "product_name": self.parse_product_name(soup),

            "brand": self.parse_brand(soup),

            "price": self.parse_price(soup),

            "original_price": self.parse_original_price(soup),

            "discount": self.parse_discount(soup),

            "rating": self.parse_rating(soup),

            "total_ratings": self.parse_total_ratings(soup),

            "availability": self.parse_availability(soup),

            "image": self.parse_image(soup),

            "reviews": self.parse_reviews(soup)

        }