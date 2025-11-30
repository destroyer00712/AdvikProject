# Electricity Bill Management System - Setup Instructions

## Step 1: Install Python Dependencies

Open Command Prompt or Terminal and run:

```bash
pip install pymysql matplotlib
```

## Step 2: Setup MySQL Database

Open MySQL Command Line Client and run these commands:

```sql
-- Create the database
CREATE DATABASE electricity_db;

-- Use the database
USE electricity_db;

-- Create the consumers table
CREATE TABLE consumers (
    consumer_id INT PRIMARY KEY,
    name VARCHAR(50),
    address VARCHAR(100),
    category VARCHAR(20),
    prev_reading INT,
    current_reading INT,
    bill FLOAT
);
```

## Step 3: Verify Table Creation

```sql
DESCRIBE consumers;
```

You should see:
| Field           | Type         | Null | Key | Default | Extra |
|-----------------|--------------|------|-----|---------|-------|
| consumer_id     | int          | NO   | PRI | NULL    |       |
| name            | varchar(50)  | YES  |     | NULL    |       |
| address         | varchar(100) | YES  |     | NULL    |       |
| category        | varchar(20)  | YES  |     | NULL    |       |
| prev_reading    | int          | YES  |     | NULL    |       |
| current_reading | int          | YES  |     | NULL    |       |
| bill            | float        | YES  |     | NULL    |       |

## Step 4: Run the Program

```bash
python electricity_bill.py
```

## Database Configuration

If your MySQL password is different, open `electricity_bill.py` and change:

```python
PASSWORD = 'Ashagana2014'  # Change this to your password
```

## Electricity Rate Structure

### Domestic Consumers

| Units       | Rate per Unit |
|-------------|---------------|
| 0 - 100     | Rs. 3.50      |
| 101 - 200   | Rs. 4.50      |
| 201 - 500   | Rs. 6.00      |
| Above 500   | Rs. 7.50      |

### Commercial Consumers

| Units       | Rate per Unit |
|-------------|---------------|
| 0 - 100     | Rs. 5.50      |
| 101 - 300   | Rs. 7.00      |
| Above 300   | Rs. 8.50      |

### Additional Charges
- Fixed Charge: Rs. 50 (Domestic) / Rs. 100 (Commercial)
- Electricity Duty: 5% of energy charges

## Sample Data (Optional)

```sql
INSERT INTO consumers VALUES (1, 'Rahul Kumar', '123 Main St', 'Domestic', 1000, 1250, 925.00);
INSERT INTO consumers VALUES (2, 'ABC Industries', '45 Industrial Area', 'Commercial', 5000, 5800, 5880.00);
INSERT INTO consumers VALUES (3, 'Sharma House', '78 Lake View', 'Domestic', 500, 620, 472.50);
```

