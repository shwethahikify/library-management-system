import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Retrieve returned books
cursor.execute("""
    SELECT *
    FROM issued_books
    WHERE return_date IS NOT NULL
""")

records = cursor.fetchall()

# Display returned books
if records:
    print("\n===== RETURNED BOOKS =====")

    for record in records:
        print(record)

else:
    print("No returned books found.")

conn.close()
