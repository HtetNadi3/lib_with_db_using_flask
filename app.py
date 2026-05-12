from db import Database
from book import Book
from library import Library

def main():
    db = Database()
    lib_tools = Library()
    
    while True:
        lib_tools.menu()
        opt = input('Choose an option: ')

        if opt == '1':
            bid = input('Enter book ID: ')
            title = input('Enter book title: ')
            author = input('Enter book author: ')
            year = input('Enter book year: ')
            new_book = Book(bid, title, author, year)
            
            if db.add_book(new_book):
                print('Book added successfully.')
            else:
                print('Error: Book ID already exists.')

        elif opt == '2':
            books = db.list_books()
            print("\n--- Library Inventory ---")
            for b in books:
                print(f"ID: {b[0]} | {b[1]} by {b[2]} ({b[3]})")

        elif opt == '3':
            id_to_remove = input('Enter book ID to remove: ')
            if db.remove_book(id_to_remove):
                print('Success: Book has been removed.')
            else:
                print('Error: Could not find a book with that ID.')

        elif opt == '4':
            bid = input('Enter book ID to update: ')
            title = input('New title: ')
            author = input('New author: ')
            year = input('New year: ')
            
            if db.update_book(title, author, year, bid):
                print('Book updated successfully.')
            else:
                print('Error: Book ID not found.')

        elif opt in ['5', '6', '7']:
            query = input('Enter search term: ')
            if opt == '5':
                results = db.find_books_by_author(query)
            elif opt == '6':
                results = db.find_books_by_year(query)
            else:
                results = db.find_books_by_title(query)
            
            print(f"\nFound {len(results)} match(es):")
            for b in results:
                print(f"ID: {b[0]} | {b[1]} by {b[2]} ({b[3]})")

        elif opt == '8':
            print('Exiting...')
            break
        else:
            print('Invalid option.')

if __name__ == '__main__':
    main()