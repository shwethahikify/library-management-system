import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Get category name
category = input("Enter Category Name: ")

# Search books
cursor.execute("""
    SELECT books.book_id,
           books.title,
           books.author,
           categories.category_name
    FROM books
    JOIN categories
    ON books.category_id = categories.category_id
    WHERE categories.category_name LIKE ?
""", ('%' + category + '%',))

records = cursor.fetchall()

# Display results
if records:
    print("\n===== SEARCH RESULTS =====")

    for book in records:
        print("Book ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("Category:", book[3])
        print("----------------------")
else:
    print("No books found in this category.")

conn.close()
