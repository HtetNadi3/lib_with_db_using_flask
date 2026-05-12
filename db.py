import sqlite3

class Database:
    def __init__(self, db_name="library.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        with self.conn:
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS books (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    year TEXT
                )
            ''')

    def add_book(self, book):
        try:
            with self.conn:
                self.conn.execute(
                    'INSERT INTO books (id, title, author, year) VALUES (?, ?, ?, ?)', 
                    (book.id, book.title, book.author, book.year)
                )
            return True
        except sqlite3.IntegrityError:
            return False

    def remove_book(self, book_id):
        with self.conn:
            cursor = self.conn.execute('DELETE FROM books WHERE id = ?', (book_id,))
            return cursor.rowcount > 0

    def list_books(self):
        cursor = self.conn.execute('SELECT * FROM books')
        return cursor.fetchall()

    def update_book(self, title, author, year, book_id):
        with self.conn:
            cursor = self.conn.execute(
                'UPDATE books SET title = ?, author = ?, year = ? WHERE id = ?', 
                (title, author, year, book_id)
            )
            return cursor.rowcount > 0

    def find_books_by_author(self, author):
        cursor = self.conn.execute('SELECT * FROM books WHERE author LIKE ?', (f'%{author}%',))
        return cursor.fetchall()

    def find_books_by_year(self, year):
        cursor = self.conn.execute('SELECT * FROM books WHERE year = ?', (year,))
        return cursor.fetchall()

    def find_books_by_title(self, title):
        cursor = self.conn.execute('SELECT * FROM books WHERE title LIKE ?', (f'%{title}%',))
        return cursor.fetchall()