import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Display categories
cursor.execute("SELECT * FROM categories")
categories = cursor.fetchall()

print("\n===== AVAILABLE CATEGORIES =====")

for category in categories:
    print(category[0], "-", category[1])

# Get Category ID
category_id = input("\nEnter Category ID: ")

# Search books by category
cursor.execute("""
    SELECT book_id, title, author
    FROM books
    WHERE category_id = ?
""", (category_id,))

books = cursor.fetchall()

# Display results
if books:
    print("\n===== FILTERED BOOKS =====")

    for book in books:
        print("Book ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("----------------------")

else:
    print("No books found in this category.")

conn.close()
