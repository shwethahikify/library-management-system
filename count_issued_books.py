import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

query = """
SELECT COUNT(*)
FROM issued_books
WHERE return_date IS NULL
"""

cursor.execute(query)

total = cursor.fetchone()[0]

print("Total Currently Issued Books:", total)

conn.close()
