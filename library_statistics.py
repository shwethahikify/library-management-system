import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM books")
total_books = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM students")
total_students = cursor.fetchone()[0]

cursor.execute("""
SELECT COUNT(*) FROM issued_books
WHERE return_date IS NULL
""")
issued_books = cursor.fetchone()[0]

available_books = total_books - issued_books

print("\n===== LIBRARY STATISTICS =====")
print("Total Books:", total_books)
print("Total Students:", total_students)
print("Issued Books:", issued_books)
print("Available Books:", available_books)

conn.close()
