import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

student_id = input("Enter Student ID: ")

query = """
SELECT book_id, issue_date, return_date
FROM issued_books
WHERE student_id = ?
"""

cursor.execute(query, (student_id,))
records = cursor.fetchall()

if records:
    print("\nStudent Borrowing History")
    print("-------------------------")

    for record in records:
        print("Book ID:", record[0])
        print("Issue Date:", record[1])
        print("Return Date:", record[2] or "Not Returned")
        print("-------------------------")
else:
    print("No borrowing history found!")

conn.close()
