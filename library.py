
class Library:
    def __init__(self, book):
        self.book = book
        self.issued = book.issued

    def view_books(self):
        print(self.book.books.to_string(index=False))

    def search_book(self):
        key = input("Enter Book ID or Title: ").strip()
        b = self.book.books
        result = b[(b["Book ID"] == key) |
                   b["Title"].str.contains(key, case=False, regex=False)]
        print(result.to_string(index=False) if not result.empty else "Book not found!")

    def issue_book(self):
        bid = input("Book ID: ").strip()
        rows = self.book.books.index[self.book.books["Book ID"] == bid]

        if len(rows) == 0:
            print("Book not found!")
            return

        i = rows[0]
        qty = int(self.book.books.at[i, "Quantity"])

        if qty <= 0:
            print("No copies available!")
            return

        name = input("Student Name: ").strip()
        sid = input("Student ID: ").strip()

        if not name or not sid:
            print("Invalid student details!")
            return

        self.book.books.at[i, "Quantity"] = str(qty - 1)
        self.issued.loc[len(self.issued)] = [bid, name, sid]
        self.book.save()
        print("Book issued successfully!")

    def return_book(self):
        bid = input("Book ID: ").strip()
        sid = input("Student ID: ").strip()

        rows = self.issued.index[(self.issued["Book ID"] == bid) &
                                 (self.issued["Student ID"] == sid)]
        books = self.book.books.index[self.book.books["Book ID"] == bid]

        if len(rows) == 0 or len(books) == 0:
            print("Issued record not found!")
            return

        i = books[0]
        self.book.books.at[i, "Quantity"] = str(
            int(self.book.books.at[i, "Quantity"]) + 1)

        self.issued = self.issued.drop(rows[0]).reset_index(drop=True)
        self.book.issued = self.issued
        self.book.save()
        print("Book returned successfully!")

    def view_issued_books(self):
        print(self.issued.to_string(index=False)
              if not self.issued.empty else "No books issued.")
