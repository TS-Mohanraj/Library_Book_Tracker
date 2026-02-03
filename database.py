import pymysql

def get_connection():
    return pymysql.connect(host="localhost",user="root",password="password",database="mybooks")

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS books(book_id INT AUTO_INCREMENT PRIMARY KEY,title VARCHAR(100),author VARCHAR(100),category VARCHAR(50),quantity INT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS borrow_books(borrow_id INT AUTO_INCREMENT PRIMARY KEY,book_id INT,borrower_name VARCHAR(100),borrower_date DATE,FOREIGN KEY(book_id) REFERENCES books(book_id))""")

    cursor.close()
    conn.close()
    