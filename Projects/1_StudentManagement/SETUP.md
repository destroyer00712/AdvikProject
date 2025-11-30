# Student Management System - Setup Instructions

## Step 1: Install Python Dependencies

Open Command Prompt or Terminal and run:

```bash
pip install pymysql matplotlib
```

## Step 2: Setup MySQL Database

Open MySQL Command Line Client and run these commands:

```sql
-- Create the database
CREATE DATABASE student_db;

-- Use the database
USE student_db;

-- Create the students table
CREATE TABLE students (
    roll_no INT PRIMARY KEY,
    name VARCHAR(50),
    class VARCHAR(20),
    marks FLOAT
);
```

## Step 3: Verify Table Creation

```sql
DESCRIBE students;
```

You should see:
| Field   | Type        | Null | Key | Default | Extra |
|---------|-------------|------|-----|---------|-------|
| roll_no | int         | NO   | PRI | NULL    |       |
| name    | varchar(50) | YES  |     | NULL    |       |
| class   | varchar(20) | YES  |     | NULL    |       |
| marks   | float       | YES  |     | NULL    |       |

## Step 4: Run the Program

```bash
python student_management.py
```

## Database Configuration

If your MySQL password is different, open `student_management.py` and change:

```python
PASSWORD = 'Ashagana2014'  # Change this to your password
```

## Sample Data (Optional)

To add some test data:

```sql
INSERT INTO students VALUES (1, 'Rahul Kumar', '12-A', 85.5);
INSERT INTO students VALUES (2, 'Priya Sharma', '12-B', 92.0);
INSERT INTO students VALUES (3, 'Amit Singh', '12-A', 78.5);
```
