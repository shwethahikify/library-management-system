import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

query = """
SELECT categories.category_name, COUNT(books.book_id)
FROM categories
LEFT JOIN books
ON categories.category_id = books.category_id
GROUP BY categories.category_id, categories.category_name
"""

cursor.execute(query)

results = cursor.fetchall()

print("Books Count by Category")
print("-----------------------")

for row in results:
    print(row[0], ":", row[1], "books")

conn.close()
