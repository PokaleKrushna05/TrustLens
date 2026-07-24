from flask import Blueprint, request, jsonify

from scraper.scraper_factory import ScraperFactory

from database.product_repository import ProductRepository
from database.review_repository import ReviewRepository

from services.analysis_service import AnalysisService
from services.analysis_service import analysis_service
from services.summary_service import summary_service
from services.fake_review_service import fake_review_service
# Create Blueprint
analyze_bp = Blueprint("analyze", __name__)


@analyze_bp.route("/analyze", methods=["GET", "POST"])
def analyze():

    print("Analyze API called")

    if request.method == "GET":
        return jsonify({
            "message": "API is working. Use POST to analyze a product."
        })

    # ----------------------------
    # Receive URL
    # ----------------------------
    data = request.get_json()

    print("Received:", data)

    url = data.get("url")

    print("URL:", url)

    # ----------------------------
    # Select Scraper
    # ----------------------------
    scraper = ScraperFactory.get_scraper(url)

    print("Scraper:", type(scraper).__name__)

    # ----------------------------
    # Scrape Product
    # ----------------------------
    result = scraper.scrape(url)

    # AI analysis for every review

    for review in result["reviews"]:

        prediction = fake_review_service.predict(
            review["review"]
        )

        review["sentiment"] = prediction["sentiment"]

        review["confidence"] = prediction["confidence"]

        review["trust_score"] = prediction["trust_score"]

    # Save URL for database
    result["url"] = url

    # ----------------------------
    # AI Sentiment Analysis
    # ----------------------------
    result["reviews"] = analysis_service.analyze_reviews(
    result["reviews"]
)
    result = analysis_service.calculate_trust(result)

    result["summary"] = summary_service.summarize(
    result["reviews"]
)

    # ----------------------------
    # Save Product
    # ----------------------------
    product_id = ProductRepository.save(result)

    # ----------------------------
    # Save Reviews
    # ----------------------------
    ReviewRepository.save_reviews(
        product_id,
        result["reviews"]
    )

    print("Analysis Completed Successfully")

    return jsonify(result)