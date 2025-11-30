# Student Progress Card System - Code Explanation

## What Does This Program Do?

This program helps teachers manage student marks and generate progress cards (report cards). You can enter marks for 5 subjects, and the program automatically calculates total, percentage, and grade. It can also show a colorful graph comparing student performance.

---

## How the Code Works (Step by Step)

### 1. Calculating Grade

```python
def calculate_grade(percentage):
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
```

**Simple Explanation:**  
This function takes a percentage and returns the grade. It works like a grading chart - if you score 90 or more, you get A+. If you score between 80-89, you get A, and so on. Below 40% means Fail (F).

---

### 2. Adding a Student with Marks

```python
def add_student():
    # Get marks for 5 subjects
    english = float(input("English: "))
    maths = float(input("Maths: "))
    # ... other subjects
    
    # Calculate total and percentage
    total = english + maths + science + social + computer
    percentage = total / 5
    grade = calculate_grade(percentage)
    
    # Save to database
    sql = "INSERT INTO students VALUES (%s, %s, %s, ...)"
    cursor.execute(sql, (roll, name, class_name, english, ...))
```

**Simple Explanation:**  
When adding a new student:
1. We ask for marks in each of the 5 subjects
2. Add all marks to get total (out of 500)
3. Divide by 5 to get percentage
4. Calculate grade using the grade function
5. Save everything in the database

---

### 3. Generating Progress Card

```python
def generate_progress_card():
    print("="*50)
    print("           STUDENT PROGRESS CARD")
    print("="*50)
    print(f"Roll Number  : {data[0][0]}")
    print(f"Name         : {data[0][1]}")
    # ... print all subjects
    print(f"TOTAL        : {data[0][8]}/500")
    print(f"PERCENTAGE   : {data[0][9]:.2f}%")
    print(f"GRADE        : {data[0][10]}")
    if data[0][9] >= 40:
        print("RESULT: PASS")
    else:
        print("RESULT: FAIL")
```

**Simple Explanation:**  
This creates a nicely formatted report card. It shows the student's name, marks in each subject, total, percentage, and grade. At the bottom, it says PASS or FAIL based on whether percentage is 40% or above.

---

### 4. Updating Marks

```python
def update_marks():
    # Get new marks
    total = english + maths + science + social + computer
    percentage = total / 5
    grade = calculate_grade(percentage)
    
    # Update in database
    sql = "UPDATE students SET english=%s, maths=%s, ... WHERE roll_no=%s"
    cursor.execute(sql, (english, maths, ..., roll))
```

**Simple Explanation:**  
Sometimes marks need correction. This function:
1. Shows current marks
2. Asks for new marks
3. Recalculates total, percentage, and grade
4. Saves the changes to database

---

### 5. Showing Performance Graph

```python
def show_graph():
    # Choose colors based on performance
    colors = ['green' if p >= 60 else 'orange' if p >= 40 else 'red' for p in percentages]
    
    plt.bar(names, percentages, color=colors)
    plt.axhline(y=40, color='red', linestyle='--', label='Pass Line')
    plt.show()
```

**Simple Explanation:**  
This creates a bar chart where:
- **Green bars** = Good students (60%+)
- **Orange bars** = Just passing (40-59%)
- **Red bars** = Failing students (below 40%)
- A dashed line shows the "pass mark" at 40%

---

## The Database Table

The table stores 11 pieces of information for each student:
- roll_no (like their ID)
- name, class
- 5 subject marks (English, Maths, Science, Social, Computer)
- total (sum of all marks)
- percentage (total ÷ 5)
- grade (A+, A, B+, etc.)

---

## Key Points to Remember for Viva

1. **Total = Sum of all 5 subjects** (max 500)
2. **Percentage = Total ÷ 5** (since each subject is out of 100)
3. **Grade is auto-calculated** using if-elif conditions
4. **Pass mark is 40%** - anything below is fail
5. **Colors in graph**: Green (good), Orange (okay), Red (fail)
6. The **horizontal dashed line** in graph shows pass mark
7. **{:.2f}** formats percentage to 2 decimal places

