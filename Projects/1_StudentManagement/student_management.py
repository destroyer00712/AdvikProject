"""
Student Management System
Class XII - Informatics Practices Project
Python + MySQL using pymysql
"""

import pymysql
import matplotlib.pyplot as plt

# Database connection settings
HOST = 'localhost'
USER = 'root'
PASSWORD = 'Ashagana2014'
DATABASE = 'student_db'

def connect_db():
    """Connect to the MySQL database"""
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)

def insert_student():
    """Insert a new student record"""
    conn = connect_db()
    cursor = conn.cursor()
    
    roll = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")
    class_name = input("Enter Class: ")
    marks = float(input("Enter Marks: "))
    
    sql = "INSERT INTO students VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (roll, name, class_name, marks))
    
    print("Student record inserted successfully!")
    conn.commit()
    conn.close()

def search_student():
    """Search for a student by roll number"""
    conn = connect_db()
    cursor = conn.cursor()
    
    roll = int(input("Enter Roll Number to search: "))
    sql = "SELECT * FROM students WHERE roll_no = %s"
    cursor.execute(sql, (roll,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Student with Roll Number {roll} not found.")
    else:
        print(f"\nRoll Number: {data[0][0]}")
        print(f"Name: {data[0][1]}")
        print(f"Class: {data[0][2]}")
        print(f"Marks: {data[0][3]}")
    
    conn.close()

def display_all():
    """Display all student records"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM students"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No records found.")
    else:
        print("\n" + "="*50)
        print(f"{'Roll':<8}{'Name':<20}{'Class':<10}{'Marks':<10}")
        print("="*50)
        for row in data:
            print(f"{row[0]:<8}{row[1]:<20}{row[2]:<10}{row[3]:<10}")
        print("="*50)
    
    conn.close()

def update_student():
    """Update an existing student record"""
    conn = connect_db()
    cursor = conn.cursor()
    
    roll = int(input("Enter Roll Number to update: "))
    sql = "SELECT * FROM students WHERE roll_no = %s"
    cursor.execute(sql, (roll,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Student with Roll Number {roll} not found.")
    else:
        print(f"\nCurrent Details:")
        print(f"Name: {data[0][1]}, Class: {data[0][2]}, Marks: {data[0][3]}")
        
        name = input("Enter new Name: ")
        class_name = input("Enter new Class: ")
        marks = float(input("Enter new Marks: "))
        
        sql = "UPDATE students SET name=%s, class=%s, marks=%s WHERE roll_no=%s"
        cursor.execute(sql, (name, class_name, marks, roll))
        print("Record updated successfully!")
        conn.commit()
    
    conn.close()

def delete_student():
    """Delete a student record"""
    conn = connect_db()
    cursor = conn.cursor()
    
    roll = int(input("Enter Roll Number to delete: "))
    sql = "SELECT * FROM students WHERE roll_no = %s"
    cursor.execute(sql, (roll,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Student with Roll Number {roll} not found.")
    else:
        sql = "DELETE FROM students WHERE roll_no = %s"
        cursor.execute(sql, (roll,))
        print("Record deleted successfully!")
        conn.commit()
    
    conn.close()

def show_graph():
    """Display a bar graph of student marks"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT name, marks FROM students"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No data to display.")
    else:
        names = [row[0] for row in data]
        marks = [row[1] for row in data]
        
        plt.bar(names, marks, color='blue')
        plt.xlabel('Student Name')
        plt.ylabel('Marks')
        plt.title('Student Marks Report')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    conn.close()

# Main Menu
print("\n" + "="*40)
print("   STUDENT MANAGEMENT SYSTEM")
print("="*40)

while True:
    print("\n1. Insert Student Record")
    print("2. Search Student")
    print("3. Display All Students")
    print("4. Update Student Record")
    print("5. Delete Student Record")
    print("6. Show Marks Graph")
    print("7. Exit")
    
    choice = int(input("\nEnter your choice (1-7): "))
    
    if choice == 1:
        insert_student()
    elif choice == 2:
        search_student()
    elif choice == 3:
        display_all()
    elif choice == 4:
        update_student()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        show_graph()
    elif choice == 7:
        print("Thank you for using Student Management System!")
        break
    else:
        print("Invalid choice! Please enter 1-7.")
