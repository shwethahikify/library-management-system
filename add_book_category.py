import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Create categories table if it doesn't exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        category_id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_name TEXT NOT NULL UNIQUE
    )
""")

# Get category name from user
category_name = input("Enter New Book Category: ").strip()

if not category_name:
    print("Category name cannot be empty.")

else:
    try:
        cursor.execute(
            "INSERT INTO categories (category_name) VALUES (?)",
            (category_name,)
        )

        conn.commit()
        print("Category added successfully!")

    except sqlite3.IntegrityError:
        print("This category already exists.")

# Display all categories
cursor.execute("SELECT * FROM categories")

print("\n===== BOOK CATEGORIES =====")

for category in cursor.fetchall():
    print(category[0], "-", category[1])

conn.close()
