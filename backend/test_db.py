from database.connection import connection

cursor = connection.cursor()

cursor.execute("SELECT DATABASE()")

print(cursor.fetchone())