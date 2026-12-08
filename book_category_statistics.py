import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Count total categories
cursor.execute("SELECT COUNT(*) FROM categories")
total_categories = cursor.fetchone()[0]

# Display category statistics
cursor.execute("""
    SELECT c.category_name, COUNT(b.book_id)
    FROM categories c
    LEFT JOIN books b
    ON c.category_id = b.category_id
    GROUP BY c.category_id, c.category_name
    ORDER BY c.category_name
""")

records = cursor.fetchall()

print("\n===== BOOK CATEGORY STATISTICS =====")

for category_name, book_count in records:
    print(category_name, ":", book_count, "books")

print("------------------------------------")
print("Total Categories:", total_categories)

conn.close()
