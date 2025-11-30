# Library Management System - Code Explanation

## What Does This Program Do?

This program helps a librarian manage books in a library. You can add new books, search for books, issue books to students, accept returned books, and see how many copies are available. Everything is stored in a MySQL database.

---

## How the Code Works (Step by Step)

### 1. Connecting to the Database

```python
def connect_db():
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)
```

**Simple Explanation:**  
Before we can work with our library records, we need to connect to MySQL. This is like logging into the library computer system.

---

### 2. Adding a New Book

```python
def add_book():
    book_id = int(input("Enter Book ID: "))
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    copies = int(input("Enter Number of Copies: "))
    
    sql = "INSERT INTO books VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (book_id, title, author, copies))
```

**Simple Explanation:**  
When a new book arrives at the library, we need to register it. We enter the book's ID, title, author name, and how many copies we have. The program saves this to the database.

---

### 3. Searching for a Book

```python
def search_book():
    book_id = int(input("Enter Book ID to search: "))
    sql = "SELECT * FROM books WHERE book_id = %s"
    cursor.execute(sql, (book_id,))
    data = cursor.fetchall()
```

**Simple Explanation:**  
If someone wants to find a specific book, we search by its ID. The database looks through all books and returns the one that matches.

---

### 4. Issuing a Book

```python
def issue_book():
    # First check if book exists and has copies available
    if data[0][3] <= 0:
        print("Sorry! No copies available.")
    else:
        sql = "UPDATE books SET copies = copies - 1 WHERE book_id = %s"
        cursor.execute(sql, (book_id,))
```

**Simple Explanation:**  
When a student wants to borrow a book:
1. First, we check if the book exists
2. Then we check if there are copies available
3. If yes, we reduce the copy count by 1 (because one book went out)

---

### 5. Returning a Book

```python
def return_book():
    sql = "UPDATE books SET copies = copies + 1 WHERE book_id = %s"
    cursor.execute(sql, (book_id,))
```

**Simple Explanation:**  
When a student returns a book, we add 1 to the copy count. This means the library now has one more copy available for others.

---

### 6. Updating Book Details

```python
def update_book():
    sql = "UPDATE books SET title=%s, author=%s, copies=%s WHERE book_id=%s"
    cursor.execute(sql, (title, author, copies, book_id))
```

**Simple Explanation:**  
If we made a mistake while entering book details (like wrong author name), we can fix it using update. Find the book by ID and change any information.

---

### 7. Deleting a Book

```python
def delete_book():
    sql = "DELETE FROM books WHERE book_id = %s"
    cursor.execute(sql, (book_id,))
```

**Simple Explanation:**  
If a book is damaged or we don't want it anymore, we remove it from the system completely.

---

### 8. Showing the Graph

```python
def show_graph():
    plt.bar(titles, copies, color='green')
    plt.xlabel('Book Title')
    plt.ylabel('Available Copies')
    plt.title('Library Book Inventory')
    plt.show()
```

**Simple Explanation:**  
This creates a bar chart showing how many copies of each book we have. It's a visual way to see our inventory at a glance.

---

## The Main Menu Loop

```python
while True:
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_book()
    elif choice == 2:
        search_book()
    # ... and so on
```

**Simple Explanation:**  
The program shows a menu and waits for you to choose. After each action, it goes back to the menu. It keeps running until you select Exit.

---

## Key Points to Remember for Viva

1. **Issue Book** reduces copies by 1
2. **Return Book** increases copies by 1
3. **copies = copies - 1** is how we update count in SQL
4. We always check if book exists before issuing/returning
5. **fetchall()** gets all matching records
6. **commit()** saves changes permanently
