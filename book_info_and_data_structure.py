# library_name = "Central Public Library"
# books_available = 700
# library_open = True

# print("Library Name:", library_name)
# print("Number of Books Available:", books_available)
# #print("Status of the library:", "Open" if library_open else "Closed")
# if library_open == True:
#     print ('the library is open')
# else:
#     print('closed')


#  #Store book categories in a tuple
# book = ['love','life','survival','existence','mythology']
# print( "categories of books:", book)



# # Store names of 5 books in a list
# book_names = ['half girlfriend', '3 mistakes of my life', 'life of pi', 'gods life', 'ramayana']
# print("Names of books:", book_names)



library_name = input("Enter Library Name: ")
number_of_books = int(input("Enter Number of Books Available: "))
library_status = input("Is the Library Open or Closed (yes / no) : ")




books = [{"book_name": "2 States", "author": "Chetan Bhagat", "category": "Biography", "book available": True},
        {"book_name": "half girlfriend", "author": "Chetan Bhagat", "category": "Love", "book available": True},
        {"book_name": "Harry Potter", "author": "J.K. Rowling", "category": "Fiction", "book available": False},
        {"book_name": "gods life", "author": "benyamin", "category": "survival", "book available": True},
        {"book_name": "life of pi", "author": "Yann Martel", "category": "Fiction", "book available": False},]

# print all book details
for book in books:
    print(book["book_name"], "|", book["author"], "|", book["category"], "|", book["book available"])

# Availability count
count = 0
for book in books:
    if book["book available"] == True:
        count = count + 1

print("Available Count:", count)
print("Total Books:", len(books))


