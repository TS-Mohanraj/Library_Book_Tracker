from database import create_table
from book import view_book,add_book,search_book
from issue import borrow_books,return_book,view_borrow_books

def main():
    create_table()
    
    while True:
        print(f"---Welcome to Library Management System---")
        print(f"1.View all books")
        print(f"2.Add books")
        print(f"3.Search the book by title")
        print(f"4.Borrow book")
        print(f"5.Return book")
        print(f"6.View borrowed books")
        print(f"7.Exit...")

        choice = input("Enter the choice:")

        match choice:
            case "1":
                view_book()
            case "2":
                add_book()
            case "3":
                search_book()
            case "4":
                borrow_books()
            case "5":
                return_book()
            case "6":
                view_borrow_books()
            case "7":
                print(f"Exiting...")
                break
            case _:
                print("Invalid choice!")

if __name__ =="__main__":
    main()