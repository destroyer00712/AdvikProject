# STUDENT PROGRESS CARD SYSTEM

## PROJECT REPORT

**For AISSCE 2025 Examination**  
As a part of the Informatics Practices Course (065)

---

## ABSTRACT

This project is a Student Progress Card System developed using Python and MySQL. It helps schools manage student academic records and generate progress cards (report cards). The system stores marks for 5 subjects (English, Maths, Science, Social Studies, Computer), automatically calculates total, percentage, and grade. Teachers can add students, update marks, generate formatted progress cards, and view performance graphs with color-coded bars.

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

### Database: `progress_db`

### Table: `students`

| Column     | Data Type   | Constraint  | Description           |
|------------|-------------|-------------|-----------------------|
| roll_no    | INT         | PRIMARY KEY | Student roll number   |
| name       | VARCHAR(50) |             | Student name          |
| class      | VARCHAR(20) |             | Class/Section         |
| english    | FLOAT       |             | English marks         |
| maths      | FLOAT       |             | Mathematics marks     |
| science    | FLOAT       |             | Science marks         |
| social     | FLOAT       |             | Social Studies marks  |
| computer   | FLOAT       |             | Computer marks        |
| total      | FLOAT       |             | Total (out of 500)    |
| percentage | FLOAT       |             | Percentage obtained   |
| grade      | VARCHAR(5)  |             | Grade (A+, A, B+...)  |

### SQL to Create Table:
```sql
CREATE TABLE students (
    roll_no INT PRIMARY KEY,
    name VARCHAR(50),
    class VARCHAR(20),
    english FLOAT,
    maths FLOAT,
    science FLOAT,
    social FLOAT,
    computer FLOAT,
    total FLOAT,
    percentage FLOAT,
    grade VARCHAR(5)
);
```

---

## KEY CODE SNIPPETS

### Grade Calculation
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

### Auto Calculate Total & Percentage
```python
total = english + maths + science + social + computer
percentage = total / 5
grade = calculate_grade(percentage)
```

### Color-Coded Graph
```python
colors = ['green' if p >= 60 else 'orange' if p >= 40 else 'red' for p in percentages]
plt.bar(names, percentages, color=colors)
plt.axhline(y=40, color='red', linestyle='--', label='Pass Line')
```

---

## FEATURES

1. **Add Student** - Enter marks for 5 subjects, auto-calculate grade
2. **Search Student** - Find by roll number
3. **Display All** - View summary of all students
4. **Generate Progress Card** - Print formatted report card
5. **Update Marks** - Modify marks, recalculate grade
6. **Delete Student** - Remove student record
7. **Performance Graph** - Color-coded bar chart with pass line

---

## BIBLIOGRAPHY

1. NCERT Informatics Practices Textbook Class XII
2. Python Documentation - https://docs.python.org
3. MySQL Documentation - https://dev.mysql.com/doc
4. pymysql Documentation - https://pymysql.readthedocs.io
5. matplotlib Documentation - https://matplotlib.org/stable/contents.html

