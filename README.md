## Library Book Tracker (Python + MySQL)

## Project Overview
The Library Book Tracker is a **console-based backend application** developed using **Python and MySQL**.  
It helps manage library books, borrowing, and returning operations through a **menu-driven interface**.

This project is built as a **practice + resume-ready backend project** to strengthen database handling and backend logic.


## Features
### Book Management
- Add new books to the library
- View all available books
- Search books by title (supports partial search)

### Borrow & Return Management
- Borrow books (checks availability)
- Return borrowed books
- View all borrowed book records

### Data Handling
- Auto-managed book availability
- Uses primary and foreign keys
- Secure SQL queries using parameterized statements

## 🛠️ Tech Stack
- **Language:** Python 3  
- **Database:** MySQL  
- **Connector:** PyMySQL  

## 📂 Project Structure
Library_Book_Tracker/ 
  ├── main.py  # Entry point (menu-driven program) 
  ├── database.py    # Database connection & table creation 
  ├── book.py        # Book-related operations 
  ├── issue.py       # Borrow & return logic 
  ├── README.md      # Project documentation 
  └── requirements.txt # Required Python packages

##  Database Schema
### Books Table
```sql
CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150),
    author VARCHAR(100),
    quantity INT
);

CREATE TABLE borrowed_books (
    borrow_id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT,
    borrower_name VARCHAR(100),
    borrow_date DATE,
    return_date DATE,
    FOREIGN KEY (book_id) REFERENCES books(book_id)
);

## How to Run the Project
1️⃣ Clone the repository
       git clone <your-repo-url>
cd Library_Book_Tracker
2️⃣ Install dependencies
       pip install -r requirements.txt
3️⃣ Create MySQL Database
       CREATE DATABASE librarydb;
       USE librarydb;
4️⃣ Update MySQL credentials
       pymysql.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="librarydb")
5️⃣ Run the application
     python main.py

## What I Learned
1.Python–MySQL integration
2.Designing relational database schemas
3.Managing foreign key relationships
4.Implementing borrow & return logic
5.Writing clean, modular backend code
6.Handling database transactions using commit()

## Future Enhancements
User login system
Fine calculation for late returns
Book category management
Export reports (Excel / PDF)
Web version using Django

## Author
Mohanraj T S
Aspiring Python & SQL Developer