from services.fake_review_service import fake_review_service

review = """
Excellent phone.
Battery backup is amazing.
Camera quality is superb.
"""

result = fake_review_service.predict(review)

print(result)