"""
Library Management System
Class XII - Informatics Practices Project
Python + MySQL using pymysql
"""

import pymysql
import matplotlib.pyplot as plt

# Database connection settings
HOST = 'localhost'
USER = 'root'
PASSWORD = 'Ashagana2014'
DATABASE = 'library_db'

def connect_db():
    """Connect to the MySQL database"""
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)

def add_book():
    """Add a new book to the library"""
    conn = connect_db()
    cursor = conn.cursor()
    
    book_id = int(input("Enter Book ID: "))
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    copies = int(input("Enter Number of Copies: "))
    
    sql = "INSERT INTO books VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (book_id, title, author, copies))
    
    print("Book added successfully!")
    conn.commit()
    conn.close()

def search_book():
    """Search for a book by ID"""
    conn = connect_db()
    cursor = conn.cursor()
    
    book_id = int(input("Enter Book ID to search: "))
    sql = "SELECT * FROM books WHERE book_id = %s"
    cursor.execute(sql, (book_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Book with ID {book_id} not found.")
    else:
        print(f"\nBook ID: {data[0][0]}")
        print(f"Title: {data[0][1]}")
        print(f"Author: {data[0][2]}")
        print(f"Available Copies: {data[0][3]}")
    
    conn.close()

def display_all_books():
    """Display all books in the library"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM books"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No books found in library.")
    else:
        print("\n" + "="*70)
        print(f"{'ID':<8}{'Title':<30}{'Author':<20}{'Copies':<10}")
        print("="*70)
        for row in data:
            print(f"{row[0]:<8}{row[1]:<30}{row[2]:<20}{row[3]:<10}")
        print("="*70)
    
    conn.close()

def issue_book():
    """Issue a book to a student"""
    conn = connect_db()
    cursor = conn.cursor()
    
    book_id = int(input("Enter Book ID to issue: "))
    sql = "SELECT * FROM books WHERE book_id = %s"
    cursor.execute(sql, (book_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Book with ID {book_id} not found.")
    elif data[0][3] <= 0:
        print("Sorry! No copies available.")
    else:
        student_name = input("Enter Student Name: ")
        # Reduce available copies by 1
        sql = "UPDATE books SET copies = copies - 1 WHERE book_id = %s"
        cursor.execute(sql, (book_id,))
        print(f"Book '{data[0][1]}' issued to {student_name} successfully!")
        conn.commit()
    
    conn.close()

def return_book():
    """Return a book to the library"""
    conn = connect_db()
    cursor = conn.cursor()
    
    book_id = int(input("Enter Book ID to return: "))
    sql = "SELECT * FROM books WHERE book_id = %s"
    cursor.execute(sql, (book_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Book with ID {book_id} not found.")
    else:
        # Increase available copies by 1
        sql = "UPDATE books SET copies = copies + 1 WHERE book_id = %s"
        cursor.execute(sql, (book_id,))
        print(f"Book '{data[0][1]}' returned successfully!")
        conn.commit()
    
    conn.close()

def update_book():
    """Update book details"""
    conn = connect_db()
    cursor = conn.cursor()
    
    book_id = int(input("Enter Book ID to update: "))
    sql = "SELECT * FROM books WHERE book_id = %s"
    cursor.execute(sql, (book_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Book with ID {book_id} not found.")
    else:
        print(f"\nCurrent Details:")
        print(f"Title: {data[0][1]}, Author: {data[0][2]}, Copies: {data[0][3]}")
        
        title = input("Enter new Title: ")
        author = input("Enter new Author: ")
        copies = int(input("Enter new Copies count: "))
        
        sql = "UPDATE books SET title=%s, author=%s, copies=%s WHERE book_id=%s"
        cursor.execute(sql, (title, author, copies, book_id))
        print("Book updated successfully!")
        conn.commit()
    
    conn.close()

def delete_book():
    """Delete a book from library"""
    conn = connect_db()
    cursor = conn.cursor()
    
    book_id = int(input("Enter Book ID to delete: "))
    sql = "SELECT * FROM books WHERE book_id = %s"
    cursor.execute(sql, (book_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Book with ID {book_id} not found.")
    else:
        sql = "DELETE FROM books WHERE book_id = %s"
        cursor.execute(sql, (book_id,))
        print("Book deleted successfully!")
        conn.commit()
    
    conn.close()

def show_graph():
    """Display a bar graph of book copies"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT title, copies FROM books"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No data to display.")
    else:
        titles = [row[0][:15] for row in data]  # Truncate long titles
        copies = [row[1] for row in data]
        
        plt.bar(titles, copies, color='green')
        plt.xlabel('Book Title')
        plt.ylabel('Available Copies')
        plt.title('Library Book Inventory')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    conn.close()

# Main Menu
print("\n" + "="*40)
print("   LIBRARY MANAGEMENT SYSTEM")
print("="*40)

while True:
    print("\n1. Add New Book")
    print("2. Search Book")
    print("3. Display All Books")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Update Book Details")
    print("7. Delete Book")
    print("8. Show Inventory Graph")
    print("9. Exit")
    
    choice = int(input("\nEnter your choice (1-9): "))
    
    if choice == 1:
        add_book()
    elif choice == 2:
        search_book()
    elif choice == 3:
        display_all_books()
    elif choice == 4:
        issue_book()
    elif choice == 5:
        return_book()
    elif choice == 6:
        update_book()
    elif choice == 7:
        delete_book()
    elif choice == 8:
        show_graph()
    elif choice == 9:
        print("Thank you for using Library Management System!")
        break
    else:
        print("Invalid choice! Please enter 1-9.")
