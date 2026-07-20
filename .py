books = ["Python", "Java", "C++", "JavaScript"]
copies = [5, 0, 3, 2]

book_info = list(zip(books, copies))
print("Books and Copies:", book_info)

available_books = list(filter(lambda book: book[1] > 0, book_info))
print("Available Books:", available_books)

late_fees = [10, 20, 15, 25]
updated_fees = list(map(lambda fee: fee + 5, late_fees))
print("Updated Late Fees:", updated_fees)

choice = input("Enter a book name: ")

for book, count in book_info:
    if book == choice:
        if count == 0:
            print("Book is unavailable.")
            exit()
        else:
            print("Book is available.")
            break
else:
    print("Book not found.")
