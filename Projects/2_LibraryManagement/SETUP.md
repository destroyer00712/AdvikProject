# Library Management System - Setup Instructions

## Step 1: Install Python Dependencies

Open Command Prompt or Terminal and run:

```bash
pip install pymysql matplotlib
```

## Step 2: Setup MySQL Database

Open MySQL Command Line Client and run these commands:

```sql
-- Create the database
CREATE DATABASE library_db;

-- Use the database
USE library_db;

-- Create the books table
CREATE TABLE books (
    book_id INT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(50),
    copies INT
);
```

## Step 3: Verify Table Creation

```sql
DESCRIBE books;
```

You should see:
| Field   | Type         | Null | Key | Default | Extra |
|---------|--------------|------|-----|---------|-------|
| book_id | int          | NO   | PRI | NULL    |       |
| title   | varchar(100) | YES  |     | NULL    |       |
| author  | varchar(50)  | YES  |     | NULL    |       |
| copies  | int          | YES  |     | NULL    |       |

## Step 4: Run the Program

```bash
python library_management.py
```

## Database Configuration

If your MySQL password is different, open `library_management.py` and change:

```python
PASSWORD = 'Ashagana2014'  # Change this to your password
```

## Sample Data (Optional)

To add some test data:

```sql
INSERT INTO books VALUES (1, 'Python Programming', 'Guido van Rossum', 5);
INSERT INTO books VALUES (2, 'Database Systems', 'C.J. Date', 3);
INSERT INTO books VALUES (3, 'Computer Networks', 'Tanenbaum', 4);
INSERT INTO books VALUES (4, 'Operating Systems', 'Galvin', 2);
```
