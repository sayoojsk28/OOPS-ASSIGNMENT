class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def borrow(self):
        if self.is_available:
            self.is_available = False
            return f"You have successfully borrowed '{self.title}'."
        else:
            return f"Sorry, '{self.title}' is currently not available."

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            return f"Thank you for returning '{self.title}'."
        else:
            return f"'{self.title}' was not borrowed."

    def __str__(self):
        status = "Available" if self.is_available else "Borrowed"
        return f"{self.title} by {self.author} ({status})"


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, title, author):
        book = Book(title, author)
        self.books.append(book)
        print(f"Book '{title}' added successfully.")

    def show_books(self):
        if not self.books:
            print("No books in the library.")
            return

        print(f"\nBooks in {self.name}:")
        for book in self.books:
            print(book)

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book(self, title):
        book = self.find_book(title)
        if book:
            print(book.borrow())
        else:
            print("Book not found in the library.")

    def return_book(self, title):
        book = self.find_book(title)
        if book:
            print(book.return_book())
        else:
            print("Book not found in the library.")

def main():
    library = Library("City Library")

    while True:
        print("\n===== Library Management System =====")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            library.add_book(title, author)

        elif choice == "2":
            library.show_books()

        elif choice == "3":
            title = input("Enter book title to borrow: ")
            library.borrow_book(title)

        elif choice == "4":
            title = input("Enter book title to return: ")
            library.return_book(title)

        elif choice == "5":
            print("Thank you for using the Library System!")
            break

        else:
            print("Invalid choice! Please select between 1-5.")


if __name__ == "__main__":
    main()