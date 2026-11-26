

class library:
    def __init__(self, library_name, books, borrowed_books):
        self.library_name = library_name
        self.books = books
        self.borrowed_books = borrowed_books

    def display_books(self):
        print("Books available in the library:")
        for book in self.books:
            print(book)

    def borrow_book(self, book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            self.borrowed_books.append(book_name)
            print(f"You have borrowed the book '{book_name}'.")
        else:
            print(f"Sorry, '{book_name}' is not available in the library.")

    def return_book(self, book_name):
        if book_name in self.borrowed_books:
            self.borrowed_books.remove(book_name)
            self.books.append(book_name)
            print(f"You have returned the book '{book_name}'.")
        else:
            print(f"'{book_name}' was not borrowed from this library.")

display_available_books = library("public Library", ["2 States", "half girlfriend", "Harry Potter", "gods life", "life of pi"], []) 
display_available_books.display_books()
