# Library Management System - Python Version

class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, book_name):
        self.books[book_name] = "Available"
        print(f"{book_name} added successfully!")

    def issue_book(self, book_name):
        if book_name in self.books and self.books[book_name] == "Available":
            self.books[book_name] = "Issued"
            print(f"{book_name} has been issued.")
        else:
            print("Book not available!")

    def return_book(self, book_name):
        if book_name in self.books and self.books[book_name] == "Issued":
            self.books[book_name] = "Available"
            print(f"{book_name} has been returned.")
        else:
            print("Invalid return request!")

    def show_books(self):
        print("\nLibrary Books:")
        for book, status in self.books.items():
            print(f"{book} - {status}")


library = Library()

library.add_book("Python Basics")
library.add_book("Java Programming")

library.issue_book("Python Basics")
library.show_books()

library.return_book("Python Basics")
library.show_books()
