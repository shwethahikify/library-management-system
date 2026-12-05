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

# Get category details
category_id = input("\nEnter Category ID to update: ")
new_name = input("Enter New Category Name: ").strip()

if not new_name:
    print("Category name cannot be empty.")

else:
    try:
        cursor.execute("""
            UPDATE categories
            SET category_name = ?
            WHERE category_id = ?
        """, (new_name, category_id))

        if cursor.rowcount > 0:
            conn.commit()
            print("Category updated successfully!")
        else:
            print("Category ID not found.")

    except sqlite3.IntegrityError:
        print("This category name already exists.")

# Display updated categories
cursor.execute("SELECT * FROM categories")

print("\n===== UPDATED CATEGORIES =====")

for category in cursor.fetchall():
    print(category[0], "-", category[1])

conn.close()
