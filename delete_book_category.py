import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Display existing categories
cursor.execute("SELECT * FROM categories")
categories = cursor.fetchall()

print("\n===== AVAILABLE CATEGORIES =====")

for category in categories:
    print(category[0], "-", category[1])

# Get category ID
category_id = input("\nEnter Category ID to delete: ")

# Delete category
cursor.execute(
    "DELETE FROM categories WHERE category_id = ?",
    (category_id,)
)

if cursor.rowcount > 0:
    conn.commit()
    print("Category deleted successfully!")
else:
    print("Category ID not found.")

# Display remaining categories
cursor.execute("SELECT * FROM categories")

print("\n===== REMAINING CATEGORIES =====")

for category in cursor.fetchall():
    print(category[0], "-", category[1])

conn.close()
