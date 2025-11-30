# Student Progress Card System - Setup Instructions

## Step 1: Install Python Dependencies

Open Command Prompt or Terminal and run:

```bash
pip install pymysql matplotlib
```

## Step 2: Setup MySQL Database

Open MySQL Command Line Client and run these commands:

```sql
-- Create the database
CREATE DATABASE progress_db;

-- Use the database
USE progress_db;

-- Create the students table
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

## Step 3: Verify Table Creation

```sql
DESCRIBE students;
```

You should see:
| Field      | Type        | Null | Key | Default | Extra |
|------------|-------------|------|-----|---------|-------|
| roll_no    | int         | NO   | PRI | NULL    |       |
| name       | varchar(50) | YES  |     | NULL    |       |
| class      | varchar(20) | YES  |     | NULL    |       |
| english    | float       | YES  |     | NULL    |       |
| maths      | float       | YES  |     | NULL    |       |
| science    | float       | YES  |     | NULL    |       |
| social     | float       | YES  |     | NULL    |       |
| computer   | float       | YES  |     | NULL    |       |
| total      | float       | YES  |     | NULL    |       |
| percentage | float       | YES  |     | NULL    |       |
| grade      | varchar(5)  | YES  |     | NULL    |       |

## Step 4: Run the Program

```bash
python progress_card.py
```

## Database Configuration

If your MySQL password is different, open `progress_card.py` and change:

```python
PASSWORD = 'Ashagana2014'  # Change this to your password
```

## Grading System Used

| Percentage | Grade |
|------------|-------|
| 90% and above | A+ |
| 80% - 89% | A |
| 70% - 79% | B+ |
| 60% - 69% | B |
| 50% - 59% | C |
| 40% - 49% | D |
| Below 40% | F (Fail) |

## Sample Data (Optional)

```sql
INSERT INTO students VALUES (1, 'Rahul Kumar', '12-A', 85, 90, 78, 82, 95, 430, 86.0, 'A');
INSERT INTO students VALUES (2, 'Priya Sharma', '12-B', 92, 88, 95, 90, 98, 463, 92.6, 'A+');
INSERT INTO students VALUES (3, 'Amit Singh', '12-A', 65, 55, 60, 58, 70, 308, 61.6, 'B');
```

