from database.connection import connection


class ProductRepository:

    @staticmethod
    def save(product):

        try:

            print("\n========== SAVING PRODUCT ==========")

            cursor = connection.cursor()

            sql = """
            INSERT INTO products
            (
                product_name,
                brand,
                price,
                rating,
                total_ratings,
                review_count,
                image,
                platform,
                product_url
            )
            VALUES
            (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """

            values = (
                product["product_name"],
                product["brand"],
                product["price"],
                product["rating"],
                product["total_ratings"],
                product["review_count"],
                product["image"],
                "Flipkart",
                product["url"]
            )

            print("Values:")
            print(values)

            cursor.execute(sql, values)

            connection.commit()

            product_id = cursor.lastrowid

            print(f"✅ Product Saved Successfully (ID = {product_id})")

            cursor.close()

            return product_id

        except Exception as e:

            print("\n❌ DATABASE ERROR")
            print(e)

            connection.rollback()

            return None