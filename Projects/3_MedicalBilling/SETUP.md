# Medical Billing System - Setup Instructions

## Step 1: Install Python Dependencies

Open Command Prompt or Terminal and run:

```bash
pip install pymysql matplotlib
```

## Step 2: Setup MySQL Database

Open MySQL Command Line Client and run these commands:

```sql
-- Create the database
CREATE DATABASE medical_db;

-- Use the database
USE medical_db;

-- Create the patients table
CREATE TABLE patients (
    patient_id INT PRIMARY KEY,
    name VARCHAR(50),
    disease VARCHAR(100),
    doctor VARCHAR(50),
    bill_amount FLOAT
);
```

## Step 3: Verify Table Creation

```sql
DESCRIBE patients;
```

You should see:
| Field       | Type         | Null | Key | Default | Extra |
|-------------|--------------|------|-----|---------|-------|
| patient_id  | int          | NO   | PRI | NULL    |       |
| name        | varchar(50)  | YES  |     | NULL    |       |
| disease     | varchar(100) | YES  |     | NULL    |       |
| doctor      | varchar(50)  | YES  |     | NULL    |       |
| bill_amount | float        | YES  |     | NULL    |       |

## Step 4: Run the Program

```bash
python medical_billing.py
```

## Database Configuration

If your MySQL password is different, open `medical_billing.py` and change:

```python
PASSWORD = 'Ashagana2014'  # Change this to your password
```

## Sample Data (Optional)

To add some test data:

```sql
INSERT INTO patients VALUES (1, 'Rahul Sharma', 'Fever', 'Dr. Gupta', 500.00);
INSERT INTO patients VALUES (2, 'Priya Singh', 'Cold', 'Dr. Mehta', 350.00);
INSERT INTO patients VALUES (3, 'Amit Kumar', 'Fracture', 'Dr. Sharma', 2500.00);
INSERT INTO patients VALUES (4, 'Neha Verma', 'Diabetes', 'Dr. Reddy', 1200.00);
```
