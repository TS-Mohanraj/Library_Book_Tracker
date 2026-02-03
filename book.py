from database import get_connection

def add_book():
    title = input("Enter book title:")
    author = input("Enter author name:")
    category = input("Enter category:")
    quantity = int(input("Enter the quantity:"))

    conn = get_connection()
    cursor = conn.cursor()

    query = """INSERT INTO books(title,author,category,quantity) VALUES(%s,%s,%s,%s)"""
    values = (title,author,category,quantity)

    cursor.execute(query,values)
    conn.commit()
    print("Book added successfully!")
    print(f"Your book id is:{cursor.lastrowid}")

    cursor.close()
    conn.close()

def view_book():

    conn = get_connection()
    cursor = conn.cursor()

    query = """SELECT * FROM books"""
    cursor.execute(query)
    books = cursor.fetchall()

    if not books:
        print("No records found!")
    else:
        print("---Book details---")
        for book in books:
            print(book)
    cursor.close()
    conn.close()

def search_book():
    title = input("Enter the book title to search:")

    conn = get_connection()
    cursor = conn.cursor()

    query = """SELECT * FROM books WHERE title LIKE %s"""
    value = ('%'+ title + '%')
    cursor.execute(query,value)
    books = cursor.fetchall()

    if not books:
        print("Book not found...")
    else:
        for book in books:
            print(book)
    cursor.close()
    conn.close()