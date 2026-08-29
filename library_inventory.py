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

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["book_id"],
            data["title"],
            data["author"],
            data["issued"]
        )


class Library:
    def __init__(self, filename="library_data.json"):
        self.filename = filename
        self.books = []
        self.books_by_id = {}
        self.books_by_title = {}
        self.books_by_author = {}
        self.load_data()

    def load_data(self):
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r") as file:
                data = json.load(file)

            self.books = []

            for book_data in data:
                book = Book.from_dict(book_data)
                self.books.append(book)

            self.create_indexes()

        except (json.JSONDecodeError, KeyError):
            self.books = []
            self.create_indexes()

    def save_data(self):
        data = []

        for book in self.books:
            data.append(book.to_dict())

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    def create_indexes(self):
        self.books_by_id = {}
        self.books_by_title = {}
        self.books_by_author = {}

        for book in self.books:
            self.books_by_id[book.book_id] = book

            title = book.title.lower()
            author = book.author.lower()

            if title not in self.books_by_title:
                self.books_by_title[title] = []

            if author not in self.books_by_author:
                self.books_by_author[author] = []

            self.books_by_title[title].append(book)
            self.books_by_author[author].append(book)

    def add_book(self, book_id, title, author):
        if book_id in self.books_by_id:
            print("Book ID already exists.")
            return

        book = Book(book_id, title, author)

        self.books.append(book)
        self.books_by_id[book_id] = book

        title_key = title.lower()
        author_key = author.lower()

        if title_key not in self.books_by_title:
            self.books_by_title[title_key] = []

        if author_key not in self.books_by_author:
            self.books_by_author[author_key] = []

        self.books_by_title[title_key].append(book)
        self.books_by_author[author_key].append(book)

        self.save_data()

        print("Book added successfully.")

    def search_by_title(self, title):
        title_key = title.lower()
        results = []

        for key in self.books_by_title:
            if title_key in key:
                for book in self.books_by_title[key]:
                    results.append(book)

        return results

    def search_by_author(self, author):
        author_key = author.lower()
        results = []

        for key in self.books_by_author:
            if author_key in key:
                for book in self.books_by_author[key]:
                    results.append(book)

        return results

    def display_books(self, books):
        if not books:
            print("No books found.")
            return

        print("\nBook ID | Title | Author | Status")
        print("-" * 60)

        for book in books:
            status = "Issued" if book.issued else "Available"

            print(
                f"{book.book_id} | "
                f"{book.title} | "
                f"{book.author} | "
                f"{status}"
            )

    def issue_book(self, book_id):
        if book_id not in self.books_by_id:
            print("Book not found.")
            return

        book = self.books_by_id[book_id]

        if book.issued:
            print("Book is already issued.")
            return

        book.issued = True
        self.save_data()

        print("Book issued successfully.")

    def return_book(self, book_id):
        if book_id not in self.books_by_id:
            print("Book not found.")
            return

        book = self.books_by_id[book_id]

        if not book.issued:
            print("Book is already available.")
            return

        book.issued = False
        self.save_data()

        print("Book returned successfully.")

    def total_books(self):
        return len(self.books)

    def issued_books_count(self):
        count = 0

        for book in self.books:
            if book.issued:
                count += 1

        return count

    def available_books_count(self):
        count = 0

        for book in self.books:
            if not book.issued:
                count += 1

        return count

    def show_report(self):
        print("\nLibrary Report")
        print("-" * 30)
        print(f"Total Books     : {self.total_books()}")
        print(f"Issued Books    : {self.issued_books_count()}")
        print(f"Available Books : {self.available_books_count()}")


def display_menu():
    print("\nLibrary Book Inventory Manager")
    print("1. Add Book")
    print("2. Display All Books")
    print("3. Search Book by Title")
    print("4. Search Book by Author")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Library Report")
    print("8. Exit")


def main():
    library = Library()

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ").strip()
            title = input("Enter Book Title: ").strip()
            author = input("Enter Author Name: ").strip()

            if not book_id or not title or not author:
                print("All fields are required.")
            else:
                library.add_book(book_id, title, author)

        elif choice == "2":
            library.display_books(library.books)

        elif choice == "3":
            title = input("Enter title to search: ").strip()

            if title:
                results = library.search_by_title(title)
                library.display_books(results)
            else:
                print("Please enter a title.")

        elif choice == "4":
            author = input("Enter author to search: ").strip()

            if author:
                results = library.search_by_author(author)
                library.display_books(results)
            else:
                print("Please enter an author.")

        elif choice == "5":
            book_id = input("Enter Book ID to issue: ").strip()

            if book_id:
                library.issue_book(book_id)
            else:
                print("Please enter a Book ID.")

        elif choice == "6":
            book_id = input("Enter Book ID to return: ").strip()

            if book_id:
                library.return_book(book_id)
            else:
                print("Please enter a Book ID.")

        elif choice == "7":
            library.show_report()

        elif choice == "8":
            print("Library Manager closed.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()