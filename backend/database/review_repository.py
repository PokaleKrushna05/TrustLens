from database.connection import connection


class ReviewRepository:

    @staticmethod
    def save_reviews(product_id, reviews):

        cursor = connection.cursor()

        sql = """
        INSERT INTO reviews
        (
            product_id,
            reviewer,
            review_title,
            review_text,
            rating,
            review_date,
            sentiment,
            confidence,
            trust_score
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        for review in reviews:

            values = (
                product_id,
                review["reviewer"],
                review["title"],
                review["review"],
                review["rating"],
                review["date"],
                review["sentiment"],
                review["confidence"],
                review["trust_score"]
            )

            cursor.execute(sql, values)

        connection.commit()

        cursor.close()