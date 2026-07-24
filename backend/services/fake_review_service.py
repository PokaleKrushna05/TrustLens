from transformers import pipeline


class FakeReviewService:

    def __init__(self):

        self.sentiment = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )

    def predict(self, review):

        result = self.sentiment(review)[0]

        score = result["score"]

        label = result["label"]

        if score > 0.98:
            trust = 95
        elif score > 0.95:
            trust = 85
        elif score > 0.90:
            trust = 75
        else:
            trust = 60

        return {
            "sentiment": label,
            "confidence": round(score * 100, 2),
            "trust_score": trust
        }


fake_review_service = FakeReviewService()