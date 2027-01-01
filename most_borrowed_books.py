import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

query = """
SELECT book_id, COUNT(*) AS borrow_count
FROM issued_books
GROUP BY book_id
ORDER BY borrow_count DESC
"""

cursor.execute(query)

books = cursor.fetchall()

print("\n===== MOST BORROWED BOOKS =====")

if books:
    for book in books:
        print("Book ID:", book[0])
        print("Times Borrowed:", book[1])
        print("----------------------")
else:
    print("No borrowing records found!")

conn.close()
