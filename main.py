from book import Book
from library import Library

def main():
    lib = Library(Book())

    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. View Books")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. View Issued Books")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            lib.view_books()
        elif choice == "2":
            lib.search_book()
        elif choice == "3":
            lib.issue_book()
        elif choice == "4":
            lib.return_book()
        elif choice == "5":
            lib.view_issued_books()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()