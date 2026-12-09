import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Check whether category_id column exists
cursor.execute("PRAGMA table_info(books)")
columns = [column[1] for column in cursor.fetchall()]

if "category_id" not in columns:
    cursor.execute("""
        ALTER TABLE books
        ADD COLUMN category_id INTEGER
    """)
    conn.commit()
    print("Category column added successfully!")

# Display available categories
cursor.execute("SELECT * FROM categories")
categories = cursor.fetchall()

print("\n===== AVAILABLE CATEGORIES =====")

for category in categories:
    print(category[0], "-", category[1])

# Display books
cursor.execute("SELECT book_id FROM books")
books = cursor.fetchall()

print("\n===== AVAILABLE BOOKS =====")

for book in books:
    print("Book ID:", book[0])

# Get user input
book_id = input("\nEnter Book ID: ")
category_id = input("Enter Category ID: ")

# Assign category to book
cursor.execute("""
    UPDATE books
    SET category_id = ?
    WHERE book_id = ?
""", (category_id, book_id))

if cursor.rowcount > 0:
    conn.commit()
    print("Book category assigned successfully!")
else:
    print("Book ID not found.")

conn.close()
