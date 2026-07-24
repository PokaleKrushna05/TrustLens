from services.sentiment_service import SentimentService
from services.fake_review_service import FakeReviewService
from services.trust_score_service import TrustScoreService


class AnalysisService:

    def __init__(self):

        self.sentiment = SentimentService()
        self.fake = FakeReviewService()
        self.trust = TrustScoreService()

    def analyze_reviews(self, reviews):

        for review in reviews:

            # Sentiment Analysis
            sentiment = self.sentiment.analyze(review["review"])

            review["sentiment"] = sentiment["label"]
            review["confidence"] = sentiment["score"]

            # Fake Review Detection
            fake = self.fake.predict(review["review"])

            review["trust_score"] = fake["trust_score"]

        return reviews

    def calculate_trust(self, product):

        product["trust_score"] = self.trust.calculate(product)

        return product


analysis_service = AnalysisService()