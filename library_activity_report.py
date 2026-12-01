import sqlite3

# Connect to database
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Count total books
cursor.execute("SELECT COUNT(*) FROM books")
total_books = cursor.fetchone()[0]

# Count registered students
cursor.execute("SELECT COUNT(*) FROM students")
total_students = cursor.fetchone()[0]

# Count total issue records
cursor.execute("SELECT COUNT(*) FROM issued_books")
total_issued = cursor.fetchone()[0]

# Count returned books
cursor.execute("""
    SELECT COUNT(*)
    FROM issued_books
    WHERE return_date IS NOT NULL
""")
returned_books = cursor.fetchone()[0]

# Count currently issued books
cursor.execute("""
    SELECT COUNT(*)
    FROM issued_books
    WHERE return_date IS NULL
""")
currently_issued = cursor.fetchone()[0]

# Display report
print("\n===== LIBRARY ACTIVITY REPORT =====")
print("Total Books:", total_books)
print("Registered Students:", total_students)
print("Total Issue Records:", total_issued)
print("Returned Books:", returned_books)
print("Currently Issued Books:", currently_issued)
print("===================================")

conn.close()
