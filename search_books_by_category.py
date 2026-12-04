import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Get category name
category_name = input("Enter Category Name: ").strip()

# Search books by category
cursor.execute("""
    SELECT b.*
    FROM books b
    JOIN categories c
    ON b.category_id = c.category_id
    WHERE c.category_name LIKE ?
""", ('%' + category_name + '%',))

records = cursor.fetchall()

# Display results
if records:
    print("\n===== BOOKS IN THIS CATEGORY =====")

    for record in records:
        print(record)
else:
    print("No books found in this category.")

conn.close()
