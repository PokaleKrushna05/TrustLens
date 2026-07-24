class TrustScoreService:

    def calculate(self, product):

        reviews = product["reviews"]

        if len(reviews) == 0:
            return 0

        # Average AI trust score
        avg_review_trust = sum(
            review["trust_score"] for review in reviews
        ) / len(reviews)

        # Percentage of positive reviews
        positive_reviews = sum(
            1 for review in reviews
            if review["sentiment"] == "POSITIVE"
        )

        positive_percent = (
            positive_reviews / len(reviews)
        ) * 100

        # Product rating score
        rating_score = (
            product["rating"] / 5
        ) * 100

        # Final Trust Score
        trust_score = (
            rating_score * 0.40 +
            positive_percent * 0.30 +
            avg_review_trust * 0.30
        )

        return round(trust_score, 2)