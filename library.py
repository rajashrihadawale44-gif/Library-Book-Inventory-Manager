import json
import os


class Book:
    def __init__(self, book_id, title, author, issued=False):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = issued

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "issued": self.issued
        }


class Library:
    def __init__(self):
        self.books = {}
        self.filename = "books.json"
        self.load_books()

    def load_books(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)

            for book_id, book_data in data.items():
                self.books[book_id] = Book(
                    book_data["book_id"],
                    book_data["title"],
                    book_data["author"],
                    book_data["issued"]
                )

    def save_books(self):
        data = {}

        for book_id, book in self.books.items():
            data[book_id] = book.to_dict()

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def add_book(self):
        book_id = input("Enter Book ID: ").strip()

        if book_id in self.books:
            print("❌ Book ID already exists.")
            return

        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()

        if not title or not author:
            print("❌ Title and author cannot be empty.")
            return

        book = Book(book_id, title, author)
        self.books[book_id] = book
        self.save_books()

        print("✅ Book added successfully.")

    def search_book(self):
        keyword = input("Enter title or author to search: ").strip().lower()

        found = False

        for book in self.books.values():
            if keyword in book.title.lower() or keyword in book.author.lower():
                status = "Issued" if book.issued else "Available"

                print(
                    f"ID: {book.book_id} | "
                    f"Title: {book.title} | "
                    f"Author: {book.author} | "
                    f"Status: {status}"
                )

                found = True

        if not found:
            print("❌ No books found.")

    def issue_book(self):
        book_id = input("Enter Book ID to issue: ").strip()

        if book_id not in self.books:
            print("❌ Book not found.")
            return

        book = self.books[book_id]

        if book.issued:
            print("❌ Book is already issued.")
            return

        book.issued = True
        self.save_books()

        print("✅ Book issued successfully.")

    def return_book(self):
        book_id = input("Enter Book ID to return: ").strip()

        if book_id not in self.books:
            print("❌ Book not found.")
            return

        book = self.books[book_id]

        if not book.issued:
            print("❌ Book is already available.")
            return

        book.issued = False
        self.save_books()

        print("✅ Book returned successfully.")

    def display_books(self):
        if not self.books:
            print("📚 No books available.")
            return

        print("\n========== ALL BOOKS ==========")

        for book in self.books.values():
            status = "Issued" if book.issued else "Available"

            print(
                f"ID: {book.book_id} | "
                f"Title: {book.title} | "
                f"Author: {book.author} | "
                f"Status: {status}"
            )

        print("===============================\n")


def main():
    library = Library()

    while True:
        print("\n========== LIBRARY BOOK INVENTORY MANAGER ==========")
        print("1. Add Book")
        print("2. Search Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Display All Books")
        print("6. Exit")
        print("====================================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            library.add_book()

        elif choice == "2":
            library.search_book()

        elif choice == "3":
            library.issue_book()

        elif choice == "4":
            library.return_book()

        elif choice == "5":
            library.display_books()

        elif choice == "6":
            print("Thank you for using Library Book Inventory Manager! 👋")
            break

        else:
            print("❌ Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
    main()