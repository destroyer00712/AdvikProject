# LIBRARY MANAGEMENT SYSTEM

## PROJECT REPORT

**For AISSCE 2025 Examination**  
As a part of the Informatics Practices Course (065)

---

## ABSTRACT

This project is a Library Management System developed using Python and MySQL. It helps librarians manage book inventory, track book issues and returns, and maintain library records efficiently. The system provides features to add new books, search books, issue books to students, accept returns, update book information, and delete records. A graphical representation of book inventory is also available using matplotlib.

**Technologies Used:**
- Python 3.x
- MySQL Database
- pymysql (MySQL connector)
- matplotlib (for graphs)

---

## SYSTEM REQUIREMENTS

### Hardware Requirements
- Processor: 2.0 GHz or higher
- RAM: 2 GB minimum
- Storage: 100 MB free space
- Monitor: VGA or higher resolution

### Software Requirements
- Operating System: Windows 10/11 or Linux
- Python 3.8 or higher
- MySQL Server 8.0
- Required Python modules: pymysql, matplotlib

---

## DATABASE DESIGN

### Database: `library_db`

### Table: `books`

| Column  | Data Type     | Constraint  | Description            |
|---------|---------------|-------------|------------------------|
| book_id | INT           | PRIMARY KEY | Unique book identifier |
| title   | VARCHAR(100)  |             | Book title             |
| author  | VARCHAR(50)   |             | Author name            |
| copies  | INT           |             | Available copies       |

### SQL to Create Table:
```sql
CREATE TABLE books (
    book_id INT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(50),
    copies INT
);
```

---

## KEY CODE SNIPPETS

### Database Connection
```python
import pymysql

def connect_db():
    return pymysql.connect(
        host='localhost', 
        user='root', 
        password='Ashagana2014', 
        database='library_db'
    )
```

### Issue Book (Reduce Copies)
```python
sql = "UPDATE books SET copies = copies - 1 WHERE book_id = %s"
cursor.execute(sql, (book_id,))
conn.commit()
```

### Return Book (Increase Copies)
```python
sql = "UPDATE books SET copies = copies + 1 WHERE book_id = %s"
cursor.execute(sql, (book_id,))
conn.commit()
```

### Graph Generation
```python
plt.bar(titles, copies, color='green')
plt.xlabel('Book Title')
plt.ylabel('Available Copies')
plt.title('Library Book Inventory')
plt.show()
```

---

## FEATURES

1. **Add Book** - Add new books to library inventory
2. **Search Book** - Find books by book ID
3. **Display All** - View all books in library
4. **Issue Book** - Lend book to student (reduces count)
5. **Return Book** - Accept returned book (increases count)
6. **Update Book** - Modify book details
7. **Delete Book** - Remove book from system
8. **Inventory Graph** - Visual chart of available copies

---

## BIBLIOGRAPHY

1. NCERT Informatics Practices Textbook Class XII
2. Python Documentation - https://docs.python.org
3. MySQL Documentation - https://dev.mysql.com/doc
4. pymysql Documentation - https://pymysql.readthedocs.io
5. matplotlib Documentation - https://matplotlib.org/stable/contents.html
