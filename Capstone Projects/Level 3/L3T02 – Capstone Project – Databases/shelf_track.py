import sqlite3

def create_connection(db_file):
    """Create a database connection to the SQLite database specified by db_file."""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(e)
    return conn

def create_table(conn, create_table_sql):
    """Create a table from the create_table_sql statement."""
    try:
        c = conn.cursor()
        c.execute(create_table_sql)
    except sqlite3.Error as e:
        print(e)

def init_database():
    """Initialize the database by creating tables and populating initial data if necessary."""
    database = "ebookstore.db"

    sql_create_book_table = """CREATE TABLE IF NOT EXISTS book (
                                id INTEGER PRIMARY KEY,
                                title TEXT NOT NULL,
                                authorID INTEGER NOT NULL,
                                qty INTEGER NOT NULL
                            );"""

    sql_create_author_table = """CREATE TABLE IF NOT EXISTS author (
                                id INTEGER PRIMARY KEY,
                                name TEXT NOT NULL,
                                country TEXT NOT NULL
                            );"""

    conn = create_connection(database)

    if conn is not None:
        create_table(conn, sql_create_book_table)
        create_table(conn, sql_create_author_table)
        populate_initial_data(conn)
        conn.close()
    else:
        print("Error! Cannot create the database connection.")

def populate_initial_data(conn):
    """Populate the tables with initial data if not already present."""
    books = [
        (3001, "A Tale of Two Cities", 1290, 30),
        (3002, "Harry Potter and the Philosopher's Stone", 8937, 40),
        (3003, "The Lion, the Witch and the Wardrobe", 2356, 25),
        (3004, "The Lord of the Rings", 6380, 37),
        (3005, "Alice’s Adventures in Wonderland", 5620, 12)
    ]

    authors = [
        (1290, "Charles Dickens", "England"),
        (8937, "J.K. Rowling", "England"),
        (2356, "C.S. Lewis", "Ireland"),
        (6380, "J.R.R. Tolkien", "South Africa"),
        (5620, "Lewis Carroll", "England")
    ]

    try:
        cur = conn.cursor()
        for book in books:
            cur.execute("INSERT OR IGNORE INTO book (id, title, authorID, qty) VALUES (?, ?, ?, ?)", book)
        for author in authors:
            cur.execute("INSERT OR IGNORE INTO author (id, name, country) VALUES (?, ?, ?)", author)
        conn.commit()
    except sqlite3.Error as e:
        print(e)

def add_new_book():
    """Add a new book to the database, handling new authors if necessary."""
    conn = create_connection("ebookstore.db")
    if conn is not None:
        with conn:
            try:
                book_id = int(input("Enter book ID (4 digits): "))
                if len(str(book_id)) != 4 or not isinstance(book_id, int):
                    raise ValueError("Book ID must be a 4-digit integer.")

                title = input("Enter book title: ").strip()
                if not title:
                    raise ValueError("Title cannot be empty.")

                author_id = int(input("Enter author ID (4 digits): "))
                if len(str(author_id)) != 4 or not isinstance(author_id, int):
                    raise ValueError("Author ID must be a 4-digit integer.")

                qty = int(input("Enter quantity: "))
                if qty < 0:
                    raise ValueError("Quantity cannot be negative.")

                cur = conn.cursor()
                cur.execute("SELECT id FROM author WHERE id = ?", (author_id,))
                if cur.fetchone() is None:
                    name = input("Author not found. Enter author name: ").strip()
                    if not name:
                        raise ValueError("Author name cannot be empty.")
                    country = input("Enter author country: ").strip()
                    if not country:
                        raise ValueError("Author country cannot be empty.")
                    cur.execute("INSERT INTO author (id, name, country) VALUES (?, ?, ?)", (author_id, name, country))

                cur.execute("INSERT INTO book (id, title, authorID, qty) VALUES (?, ?, ?, ?)", (book_id, title, author_id, qty))
                conn.commit()
                print("Book added successfully.")
            except ValueError as ve:
                print(f"Invalid input: {ve}")
            except sqlite3.IntegrityError:
                print("Book ID or Author ID already exists or constraint violated.")
            except sqlite3.Error as e:
                print(f"Database error: {e}")
    else:
        print("Error! Cannot create the database connection.")

def update_book():
    """Update book or author information based on user input."""
    conn = create_connection("ebookstore.db")
    if conn is not None:
        with conn:
            try:
                book_id = int(input("Enter book ID to update: "))
                if len(str(book_id)) != 4:
                    raise ValueError("Book ID must be a 4-digit integer.")

                cur = conn.cursor()
                cur.execute("""
                    SELECT b.title, b.qty, b.authorID, a.name, a.country
                    FROM book b
                    INNER JOIN author a ON b.authorID = a.id
                    WHERE b.id = ?
                """, (book_id,))
                result = cur.fetchone()
                if result is None:
                    print("Book not found.")
                    return

                title, qty, author_id, name, country = result
                print("\nCurrent details:")
                print(f"Title: {title}")
                print(f"Quantity: {qty}")
                print(f"Author ID: {author_id}")
                print(f"Author's Name: {name}")
                print(f"Author's Country: {country}")

                update_choice = input("\nWhat to update (qty/title/authorID/name/country)? Default is qty: ").strip().lower() or "qty"

                if update_choice == "qty":
                    new_qty = int(input("Enter new quantity: "))
                    if new_qty < 0:
                        raise ValueError("Quantity cannot be negative.")
                    cur.execute("UPDATE book SET qty = ? WHERE id = ?", (new_qty, book_id))

                elif update_choice == "title":
                    new_title = input("Enter new title: ").strip()
                    if not new_title:
                        raise ValueError("Title cannot be empty.")
                    cur.execute("UPDATE book SET title = ? WHERE id = ?", (new_title, book_id))

                elif update_choice == "authorid":
                    new_author_id = int(input("Enter new author ID (4 digits): "))
                    if len(str(new_author_id)) != 4:
                        raise ValueError("Author ID must be a 4-digit integer.")
                    cur.execute("SELECT id FROM author WHERE id = ?", (new_author_id,))
                    if cur.fetchone() is None:
                        new_name = input("New author not found. Enter name: ").strip()
                        if not new_name:
                            raise ValueError("Author name cannot be empty.")
                        new_country = input("Enter country: ").strip()
                        if not new_country:
                            raise ValueError("Author country cannot be empty.")
                        cur.execute("INSERT INTO author (id, name, country) VALUES (?, ?, ?)", (new_author_id, new_name, new_country))
                    cur.execute("UPDATE book SET authorID = ? WHERE id = ?", (new_author_id, book_id))

                elif update_choice == "name":
                    new_name = input("Enter new author's name: ").strip()
                    if not new_name:
                        raise ValueError("Author name cannot be empty.")
                    cur.execute("UPDATE author SET name = ? WHERE id = ?", (new_name, author_id))

                elif update_choice == "country":
                    new_country = input("Enter new author's country: ").strip()
                    if not new_country:
                        raise ValueError("Author country cannot be empty.")
                    cur.execute("UPDATE author SET country = ? WHERE id = ?", (new_country, author_id))

                else:
                    raise ValueError("Invalid update choice.")

                conn.commit()
                print("Book updated successfully.")
            except ValueError as ve:
                print(f"Invalid input: {ve}")
            except sqlite3.Error as e:
                print(f"Database error: {e}")
    else:
        print("Error! Cannot create the database connection.")

def delete_book():
    """Delete a book from the database by ID."""
    conn = create_connection("ebookstore.db")
    if conn is not None:
        with conn:
            try:
                book_id = int(input("Enter book ID to delete: "))
                if len(str(book_id)) != 4:
                    raise ValueError("Book ID must be a 4-digit integer.")

                cur = conn.cursor()
                cur.execute("DELETE FROM book WHERE id = ?", (book_id,))
                if cur.rowcount == 0:
                    print("Book not found.")
                else:
                    conn.commit()
                    print("Book deleted successfully.")
            except ValueError as ve:
                print(f"Invalid input: {ve}")
            except sqlite3.Error as e:
                print(f"Database error: {e}")
    else:
        print("Error! Cannot create the database connection.")

def search_books():
    """Search for books by title or author name and display availability."""
    conn = create_connection("ebookstore.db")
    if conn is not None:
        with conn:
            try:
                search_term = input("Enter search term (title or author name): ").strip()
                if not search_term:
                    raise ValueError("Search term cannot be empty.")

                cur = conn.cursor()
                cur.execute("""
                    SELECT b.id, b.title, a.name, b.qty
                    FROM book b
                    INNER JOIN author a ON b.authorID = a.id
                    WHERE b.title LIKE ? OR a.name LIKE ?
                """, (f"%{search_term}%", f"%{search_term}%"))
                results = cur.fetchall()

                if not results:
                    print("No books found.")
                else:
                    print("\nSearch results:")
                    for book_id, title, name, qty in results:
                        print(f"ID: {book_id}, Title: {title}, Author: {name}, Quantity: {qty}")
            except ValueError as ve:
                print(f"Invalid input: {ve}")
            except sqlite3.Error as e:
                print(f"Database error: {e}")
    else:
        print("Error! Cannot create the database connection.")

def view_all_books():
    """View details of all books, displaying title, author's name, and country."""
    conn = create_connection("ebookstore.db")
    if conn is not None:
        with conn:
            try:
                print("Attempting to fetch all books...")
                cur = conn.cursor()
                cur.execute("""
                    SELECT b.title, a.name, a.country
                    FROM book b
                    INNER JOIN author a ON b.authorID = a.id
                """)
                results = cur.fetchall()
                print(f"Fetched {len(results)} records.")

                if not results:
                    print("No books in the database.")
                else:
                    for title, name, country in results:
                        print("\nDetails")
                        print("--------------------------------------------------")
                        print(f"Title: {title}")
                        print(f"Author's Name: {name}")
                        print(f"Author's Country: {country}")
                        print("--------------------------------------------------")
            except sqlite3.Error as e:
                print(f"Database error occurred: {e}")
            except Exception as e:
                print(f"Unexpected error: {e}")
    else:
        print("Error! Cannot create the database connection.")

def main():
    """Main function to run the shelf_track program with menu options."""
    init_database()

    # Debug: Check if tables and data exist
    conn = sqlite3.connect('ebookstore.db')
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
    print("Tables in database:", cur.fetchall())
    cur.execute("SELECT * FROM book;")
    print("Books:", cur.fetchall())
    cur.execute("SELECT * FROM author;")
    print("Authors:", cur.fetchall())
    conn.close()

    while True:
        print("\n1. Enter book")
        print("2. Update book")
        print("3. Delete book")
        print("4. Search books")
        print("5. View details of all books")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            add_new_book()
        elif choice == '2':
            update_book()
        elif choice == '3':
            delete_book()
        elif choice == '4':
            search_books()
        elif choice == '5':
            view_all_books()
        elif choice == '0':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()