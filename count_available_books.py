import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

query = """
SELECT COUNT(*)
FROM books
WHERE book_id NOT IN (
    SELECT book_id
    FROM issued_books
    WHERE return_date IS NULL
)
"""

cursor.execute(query)

total = cursor.fetchone()[0]

print("Total Available Books:", total)

conn.close()
