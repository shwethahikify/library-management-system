import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT category_id, category_name
    FROM categories
""")

categories = cursor.fetchall()

if categories:
    print("\nAvailable Book Categories")
    print("-------------------------")

    for category in categories:
        print("Category ID:", category[0])
        print("Category Name:", category[1])
        print("-------------------------")
else:
    print("No categories found!")

conn.close()
