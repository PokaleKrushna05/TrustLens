from services.sentiment_service import SentimentService

service = SentimentService()

review = "Beautiful phone for my wife. Camera, battery, performance all top notch."

result = service.analyze(review)

print(result)