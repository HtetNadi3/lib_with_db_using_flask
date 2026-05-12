class Library:
  def __init__(self):
    self.books = []

  def menu(self):
    print("Library Management System")
    print("1. Add Book")
    print("2. List Book")
    print("3. Remove Books")
    print("4. Update Book")
    print("5. Find Books by Author")
    print("6. Find Books by Year")
    print("7. Find Books by Title")
    print("8. Exit")

  def add_book(self, book):
    if self.find_books_by_id(book.id):
      print("Book with this ID already exists.")
      return
    self.books.append(book)

  def remove_book(self, book_id):
    book_to_remove = self.find_books_by_id(book_id)
    if book_to_remove:
        self.books = [b for b in self.books if b.id != book_id]
        return True
    
    return False

  def list_books(self):
    if not self.books:
      print("No books in the library.")
      return
    for book in self.books:
      print(book)

  def update_book(self, id, title=None, author=None, year=None):
    book = self.find_books_by_id(id)
    if book:
      if title:
        book.title = title
      if author:
        book.author = author
      if year:
        book.year = year
      return True
    return False
  
  def find_books_by_author(self, author):
    return [book for book in self.books if book.author == author]
  
  def find_books_by_year(self, year):
    return [book for book in self.books if book.year == year]
  
  def find_books_by_title(self, title):
    return [book for book in self.books if title.lower() in book.title.lower()]
  
  def find_books_by_id(self, id):
    for book in self.books:
      if book.id == id:
        return book
    return None