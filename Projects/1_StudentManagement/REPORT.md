# STUDENT MANAGEMENT SYSTEM

## PROJECT REPORT

**For AISSCE 2025 Examination**  
As a part of the Informatics Practices Course (065)

---

## ABSTRACT

This project is a Student Management System built using Python and MySQL. It allows users to manage student records including their roll number, name, class, and marks. The system provides a menu-driven interface to perform various operations like adding new students, searching for students, viewing all records, updating information, and deleting records. It also includes a graphical representation of student marks using matplotlib.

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

### Database: `student_db`

### Table: `students`

| Column   | Data Type    | Constraint  | Description          |
|----------|--------------|-------------|----------------------|
| roll_no  | INT          | PRIMARY KEY | Unique roll number   |
| name     | VARCHAR(50)  |             | Student's full name  |
| class    | VARCHAR(20)  |             | Class/Section        |
| marks    | FLOAT        |             | Total marks obtained |

### SQL to Create Table:
```sql
CREATE TABLE students (
    roll_no INT PRIMARY KEY,
    name VARCHAR(50),
    class VARCHAR(20),
    marks FLOAT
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
        database='student_db'
    )
```

### Insert Operation
```python
sql = "INSERT INTO students VALUES (%s, %s, %s, %s)"
cursor.execute(sql, (roll, name, class_name, marks))
conn.commit()
```

### Search Operation
```python
sql = "SELECT * FROM students WHERE roll_no = %s"
cursor.execute(sql, (roll,))
data = cursor.fetchall()
```

### Graph Generation
```python
plt.bar(names, marks, color='blue')
plt.xlabel('Student Name')
plt.ylabel('Marks')
plt.title('Student Marks Report')
plt.show()
```

---

## FEATURES

1. **Insert Student** - Add new student records to database
2. **Search Student** - Find student by roll number
3. **Display All** - View all student records in tabular format
4. **Update Student** - Modify existing student details
5. **Delete Student** - Remove student from database
6. **Marks Graph** - Visual bar chart of student marks

---

## BIBLIOGRAPHY

1. NCERT Informatics Practices Textbook Class XII
2. Python Documentation - https://docs.python.org
3. MySQL Documentation - https://dev.mysql.com/doc
4. pymysql Documentation - https://pymysql.readthedocs.io
5. matplotlib Documentation - https://matplotlib.org/stable/contents.html
