import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Retrieve all categories
cursor.execute("""
    SELECT * FROM categories
    ORDER BY category_name
""")

categories = cursor.fetchall()

# Display categories
print("\n===== BOOK CATEGORY LIST =====")

if categories:
    for category in categories:
        print("Category ID:", category[0])
        print("Category Name:", category[1])
        print("-------------------------")
else:
    print("No book categories found.")

print("Total Categories:", len(categories))

conn.close()
