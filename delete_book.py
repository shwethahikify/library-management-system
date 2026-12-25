import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

book_id = input("Enter Book ID to delete: ")

cursor.execute(
    "SELECT title FROM books WHERE book_id = ?",
    (book_id,)
)

book = cursor.fetchone()

if book:
    confirm = input("Are you sure you want to delete this book? (yes/no): ")

    if confirm.lower() == "yes":
        cursor.execute(
            "DELETE FROM books WHERE book_id = ?",
            (book_id,)
        )
        conn.commit()
        print("Book deleted successfully!")
    else:
        print("Deletion cancelled.")
else:
    print("Book ID not found!")

conn.close()
