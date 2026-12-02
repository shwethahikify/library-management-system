import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Create categories table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        category_id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_name TEXT NOT NULL UNIQUE
    )
""")

# Add sample categories
categories = [
    ("Artificial Intelligence",),
    ("Machine Learning",),
    ("Python Programming",),
    ("Java Programming",),
    ("Database Management",)
]

for category in categories:
    cursor.execute(
        "INSERT OR IGNORE INTO categories (category_name) VALUES (?)",
        category
    )

conn.commit()

# Display categories
cursor.execute("SELECT * FROM categories")
records = cursor.fetchall()

print("\n===== BOOK CATEGORIES =====")

for record in records:
    print("ID:", record[0], "| Category:", record[1])

print("===========================")

conn.close()
