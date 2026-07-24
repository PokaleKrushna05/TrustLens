from transformers import pipeline


class SummaryService:

    def __init__(self):

       self.summarizer = pipeline(
            "summarization",
            model="sshleifer/distilbart-cnn-12-6"
        )

    def summarize(self, reviews):

        text = ""

        for review in reviews:
            text = " ".join(
            review["review"]
            for review in reviews
            if review.get("review")
        )

        # Keep within model limit
        text = text[:1024]
        # Keep input within model limits
        text = text[:1000]

        summary = self.summarizer(
            text,
            max_length=120,
            min_length=40,
            do_sample=False
        )

        return summary[0]["summary_text"]


summary_service = SummaryService()