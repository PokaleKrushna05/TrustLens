from transformers import pipeline


class SentimentService:

    def __init__(self):

        self.classifier = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )

    def analyze(self, text):

        result = self.classifier(text)[0]

        return {
            "label": result["label"],
            "score": round(result["score"], 4)
        }