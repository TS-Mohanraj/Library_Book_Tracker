from database import get_connection
from datetime import date

def borrow_books():
    book_id = int(input("Enter the book ID to borrow:"))
    
    conn = get_connection()
    cursor = conn.cursor()

    query = """SELECT quantity FROM books WHERE book_id = %s"""
    value = (book_id)
    cursor.execute(query,value)
    result = cursor.fetchone()

    if result is None:
        print("Book not found...")
    elif result[0]<=0:
        print("Book not available...")
    else:
        borrower = input("Enter the borrower name:")
        query1 = """UPDATE books SET quantity = quantity - 1 WHERE book_id = %s"""
        value1 = (book_id)
        cursor.execute(query1,value1)

        query2 = """INSERT INTO borrow_books(book_id,borrower_name,borrower_date) VALUES (%s,%s,%s)"""
        value2 = (book_id,borrower,date.today())
        cursor.execute(query2,value2)
        conn.commit()
        print("Book Borrowwed successfully!")

        cursor.close()
        conn.close()

def return_book():
    book_id = int(input("Enter the book ID to return:"))

    conn = get_connection()
    cursor = conn.cursor()

    query = """SELECT borrow_id FROM borrow_books WHERE book_id=%s LIMIT 1"""
    value = (book_id)
    cursor.execute(query,value)
    record = cursor.fetchone()

    if record is None:
        print("This book is not borrowed")
    else:
        cursor.execute("""DELETE FROM borrow_books WHERE borrow_id = %s""",(record[0]))
        cursor.execute("""UPDATE books SET quantity = quantity+1 WHERE book_id=%s""",(book_id))
        conn.commit()
        print("Book returned successfully!")
        cursor.close()
        conn.close()

def view_borrow_books():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""SELECT b.book_id,b.title,br.borrower_name,br.borrower_date FROM books b JOIN borrow_books br ON b.book_id = br.book_id""")
    records = cursor.fetchall()

    if not records:
        print("No borrowed books...")
    else:
        print("\nBorrow Books:")
        for r in records:
            print(r)
    cursor.close()
    conn.close()