"""
Student Progress Card System
Class XII - Informatics Practices Project
Python + MySQL using pymysql
"""

import pymysql
import matplotlib.pyplot as plt

# Database connection settings
HOST = 'localhost'
USER = 'root'
PASSWORD = 'Ashagana2014'
DATABASE = 'progress_db'

def connect_db():
    """Connect to the MySQL database"""
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)

def calculate_grade(percentage):
    """Calculate grade based on percentage"""
    if percentage >= 90:
        return 'A+'
    elif percentage >= 80:
        return 'A'
    elif percentage >= 70:
        return 'B+'
    elif percentage >= 60:
        return 'B'
    elif percentage >= 50:
        return 'C'
    elif percentage >= 40:
        return 'D'
    else:
        return 'F'

def add_student():
    """Add a new student with marks"""
    conn = connect_db()
    cursor = conn.cursor()
    
    roll = int(input("Enter Roll Number: "))
    name = input("Enter Student Name: ")
    class_name = input("Enter Class: ")
    
    print("\nEnter marks for each subject (out of 100):")
    english = float(input("English: "))
    maths = float(input("Maths: "))
    science = float(input("Science: "))
    social = float(input("Social Studies: "))
    computer = float(input("Computer: "))
    
    total = english + maths + science + social + computer
    percentage = total / 5
    grade = calculate_grade(percentage)
    
    sql = "INSERT INTO students VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
    cursor.execute(sql, (roll, name, class_name, english, maths, science, social, computer, total, percentage, grade))
    
    print(f"\nStudent added successfully! Grade: {grade}")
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
        print(f"English: {data[0][3]}, Maths: {data[0][4]}, Science: {data[0][5]}")
        print(f"Social: {data[0][6]}, Computer: {data[0][7]}")
        print(f"Total: {data[0][8]}, Percentage: {data[0][9]:.2f}%")
        print(f"Grade: {data[0][10]}")
    
    conn.close()

def display_all():
    """Display all student records"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT roll_no, name, class, total, percentage, grade FROM students"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No student records found.")
    else:
        print("\n" + "="*70)
        print(f"{'Roll':<8}{'Name':<20}{'Class':<8}{'Total':<10}{'%':<10}{'Grade':<6}")
        print("="*70)
        for row in data:
            print(f"{row[0]:<8}{row[1]:<20}{row[2]:<8}{row[3]:<10}{row[4]:<10.2f}{row[5]:<6}")
        print("="*70)
    
    conn.close()

def generate_progress_card():
    """Generate a formatted progress card"""
    conn = connect_db()
    cursor = conn.cursor()
    
    roll = int(input("Enter Roll Number to generate progress card: "))
    sql = "SELECT * FROM students WHERE roll_no = %s"
    cursor.execute(sql, (roll,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Student with Roll Number {roll} not found.")
    else:
        print("\n" + "="*50)
        print("           STUDENT PROGRESS CARD")
        print("="*50)
        print(f"Roll Number  : {data[0][0]}")
        print(f"Name         : {data[0][1]}")
        print(f"Class        : {data[0][2]}")
        print("-"*50)
        print("SUBJECT WISE MARKS:")
        print(f"  English       : {data[0][3]}/100")
        print(f"  Mathematics   : {data[0][4]}/100")
        print(f"  Science       : {data[0][5]}/100")
        print(f"  Social Studies: {data[0][6]}/100")
        print(f"  Computer      : {data[0][7]}/100")
        print("-"*50)
        print(f"TOTAL          : {data[0][8]}/500")
        print(f"PERCENTAGE     : {data[0][9]:.2f}%")
        print(f"GRADE          : {data[0][10]}")
        print("="*50)
        if data[0][9] >= 40:
            print("          RESULT: PASS")
        else:
            print("          RESULT: FAIL")
        print("="*50)
    
    conn.close()

def update_marks():
    """Update student marks"""
    conn = connect_db()
    cursor = conn.cursor()
    
    roll = int(input("Enter Roll Number to update: "))
    sql = "SELECT * FROM students WHERE roll_no = %s"
    cursor.execute(sql, (roll,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Student with Roll Number {roll} not found.")
    else:
        print(f"\nCurrent Marks: Eng={data[0][3]}, Maths={data[0][4]}, Sci={data[0][5]}, Soc={data[0][6]}, Comp={data[0][7]}")
        
        print("\nEnter new marks:")
        english = float(input("English: "))
        maths = float(input("Maths: "))
        science = float(input("Science: "))
        social = float(input("Social Studies: "))
        computer = float(input("Computer: "))
        
        total = english + maths + science + social + computer
        percentage = total / 5
        grade = calculate_grade(percentage)
        
        sql = """UPDATE students SET english=%s, maths=%s, science=%s, social=%s, 
                 computer=%s, total=%s, percentage=%s, grade=%s WHERE roll_no=%s"""
        cursor.execute(sql, (english, maths, science, social, computer, total, percentage, grade, roll))
        print(f"Marks updated successfully! New Grade: {grade}")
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
        print("Student record deleted successfully!")
        conn.commit()
    
    conn.close()

def show_graph():
    """Display a bar graph of student percentages"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT name, percentage FROM students"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No data to display.")
    else:
        names = [row[0] for row in data]
        percentages = [row[1] for row in data]
        
        colors = ['green' if p >= 60 else 'orange' if p >= 40 else 'red' for p in percentages]
        
        plt.bar(names, percentages, color=colors)
        plt.xlabel('Student Name')
        plt.ylabel('Percentage')
        plt.title('Student Performance Report')
        plt.axhline(y=40, color='red', linestyle='--', label='Pass Line')
        plt.xticks(rotation=45)
        plt.legend()
        plt.tight_layout()
        plt.show()
    
    conn.close()

# Main Menu
print("\n" + "="*40)
print("   STUDENT PROGRESS CARD SYSTEM")
print("="*40)

while True:
    print("\n1. Add Student with Marks")
    print("2. Search Student")
    print("3. Display All Students")
    print("4. Generate Progress Card")
    print("5. Update Marks")
    print("6. Delete Student")
    print("7. Show Performance Graph")
    print("8. Exit")
    
    choice = int(input("\nEnter your choice (1-8): "))
    
    if choice == 1:
        add_student()
    elif choice == 2:
        search_student()
    elif choice == 3:
        display_all()
    elif choice == 4:
        generate_progress_card()
    elif choice == 5:
        update_marks()
    elif choice == 6:
        delete_student()
    elif choice == 7:
        show_graph()
    elif choice == 8:
        print("Thank you for using Student Progress Card System!")
        break
    else:
        print("Invalid choice! Please enter 1-8.")

