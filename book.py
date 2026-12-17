import pandas as pd

class Book:
    def __init__(self):
        self.books = pd.read_csv("library_data.csv", dtype=str).fillna("")
        self.issued = pd.read_csv("issued_books.csv", dtype=str).fillna("")

    def save(self):
        self.books.to_csv("library_data.csv", index=False)
        self.issued.to_csv("issued_books.csv", index=False)