import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Retrieve books with category names
cursor.execute("""
    SELECT books.book_id,
           books.title,
           books.author,
           categories.category_name
    FROM books
    LEFT JOIN categories
    ON books.category_id = categories.category_id
""")

records = cursor.fetchall()

# Display book details
print("\n===== BOOKS WITH CATEGORIES =====")

if records:
    for book in records:
        print("Book ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("Category:", book[3] or "Not Assigned")
        print("-----------------------------")
else:
    print("No books found.")

conn.close()
