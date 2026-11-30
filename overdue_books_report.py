import sqlite3
from datetime import datetime

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

allowed_days = 14
today = datetime.today().date()

# Get currently issued books
cursor.execute("""
    SELECT *
    FROM issued_books
    WHERE return_date IS NULL
""")

records = cursor.fetchall()

print("\n===== OVERDUE BOOKS REPORT =====")

found = False

for record in records:
    issue_date = datetime.strptime(
        record[3], "%Y-%m-%d"
    ).date()

    borrowed_days = (today - issue_date).days

    if borrowed_days > allowed_days:
        overdue_days = borrowed_days - allowed_days

        print("Issue Record:", record)
        print("Overdue Days:", overdue_days)
        print("-----------------------------")

        found = True

if not found:
    print("No overdue books found.")

conn.close()
