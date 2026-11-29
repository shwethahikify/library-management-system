import sqlite3
from datetime import datetime

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Fine settings
allowed_days = 14
fine_per_day = 5
total_fine = 0

# Get issued book records
cursor.execute("""
    SELECT issue_date, return_date
    FROM issued_books
""")

records = cursor.fetchall()

# Calculate total fine
today = datetime.today().date()

for issue_date, return_date in records:
    start_date = datetime.strptime(
        issue_date, "%Y-%m-%d"
    ).date()

    if return_date:
        end_date = datetime.strptime(
            return_date, "%Y-%m-%d"
        ).date()
    else:
        end_date = today

    borrowed_days = (end_date - start_date).days
    overdue_days = max(0, borrowed_days - allowed_days)

    total_fine += overdue_days * fine_per_day

# Display report
print("===== TOTAL FINE REPORT =====")
print("Total Fine Collected/Outstanding: ₹", total_fine)
print("=============================")

conn.close()
