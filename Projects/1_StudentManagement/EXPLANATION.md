# Student Management System - Code Explanation

## What Does This Program Do?

This program helps you manage student records in a school. You can add new students, find students, see all students, change their details, or remove them. It stores everything in a MySQL database.

---

## How the Code Works (Step by Step)

### 1. Connecting to the Database

```python
def connect_db():
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)
```

**Simple Explanation:**  
Think of this like opening a door to a filing cabinet. Before we can add or read student files, we need to open the cabinet first. This function opens our connection to MySQL.

---

### 2. Adding a New Student (Insert)

```python
def insert_student():
    roll = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")
    # ... get other details
    sql = "INSERT INTO students VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (roll, name, class_name, marks))
```

**Simple Explanation:**  
This is like filling out a new student admission form. We ask for the roll number, name, class, and marks. Then we save this information into our database table. The `%s` are like blank spaces that get filled with the actual values.

---

### 3. Finding a Student (Search)

```python
def search_student():
    roll = int(input("Enter Roll Number to search: "))
    sql = "SELECT * FROM students WHERE roll_no = %s"
    cursor.execute(sql, (roll,))
    data = cursor.fetchall()
```

**Simple Explanation:**  
Imagine you want to find a specific student's file. You tell the computer "find me the student with roll number 5" and it looks through all records to find that one student. `fetchall()` brings back whatever it found.

---

### 4. Showing All Students (Display)

```python
def display_all():
    sql = "SELECT * FROM students"
    cursor.execute(sql)
    data = cursor.fetchall()
    for row in data:
        print(row)
```

**Simple Explanation:**  
This is like opening the drawer and reading every file one by one. The `for row in data` goes through each student record and prints it on screen.

---

### 5. Changing Student Details (Update)

```python
def update_student():
    sql = "UPDATE students SET name=%s, class=%s, marks=%s WHERE roll_no=%s"
    cursor.execute(sql, (name, class_name, marks, roll))
```

**Simple Explanation:**  
Sometimes a student's information changes - maybe they moved to a different class or their marks were entered wrong. This function finds the student by roll number and changes their details to the new values.

---

### 6. Removing a Student (Delete)

```python
def delete_student():
    sql = "DELETE FROM students WHERE roll_no = %s"
    cursor.execute(sql, (roll,))
```

**Simple Explanation:**  
If a student leaves the school, we need to remove their record. This finds the student by roll number and removes them from the database.

---

### 7. Showing Marks Graph

```python
def show_graph():
    plt.bar(names, marks, color='blue')
    plt.xlabel('Student Name')
    plt.ylabel('Marks')
    plt.show()
```

**Simple Explanation:**  
This creates a bar chart showing each student's marks. It's like making a visual report card where you can easily compare how different students performed.

---

## The Main Menu

```python
while True:
    choice = int(input("Enter your choice: "))
    if choice == 1:
        insert_student()
    # ... and so on
```

**Simple Explanation:**  
The program keeps running in a loop, showing you options and waiting for you to pick one. When you pick a number, it runs that function. It only stops when you choose option 7 (Exit).

---

## Key Points to Remember for Viva

1. **pymysql** - Library that lets Python talk to MySQL
2. **cursor** - Like a pointer that executes SQL commands
3. **execute()** - Runs the SQL command
4. **fetchall()** - Gets all results from a query
5. **commit()** - Saves changes to database (important for INSERT, UPDATE, DELETE)
6. **close()** - Closes the database connection when done
