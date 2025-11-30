# Water Connection Billing System - Setup Instructions

## Step 1: Install Python Dependencies

Open Command Prompt or Terminal and run:

```bash
pip install pymysql matplotlib
```

## Step 2: Setup MySQL Database

Open MySQL Command Line Client and run these commands:

```sql
-- Create the database
CREATE DATABASE water_db;

-- Use the database
USE water_db;

-- Create the connections table
CREATE TABLE connections (
    conn_id INT PRIMARY KEY,
    name VARCHAR(50),
    address VARCHAR(100),
    conn_type VARCHAR(20),
    units FLOAT,
    bill FLOAT
);
```

## Step 3: Verify Table Creation

```sql
DESCRIBE connections;
```

You should see:
| Field     | Type         | Null | Key | Default | Extra |
|-----------|--------------|------|-----|---------|-------|
| conn_id   | int          | NO   | PRI | NULL    |       |
| name      | varchar(50)  | YES  |     | NULL    |       |
| address   | varchar(100) | YES  |     | NULL    |       |
| conn_type | varchar(20)  | YES  |     | NULL    |       |
| units     | float        | YES  |     | NULL    |       |
| bill      | float        | YES  |     | NULL    |       |

## Step 4: Run the Program

```bash
python water_connection.py
```

## Database Configuration

If your MySQL password is different, open `water_connection.py` and change:

```python
PASSWORD = 'Ashagana2014'  # Change this to your password
```

## Water Bill Rate Structure

| Usage (KL)  | Rate per KL |
|-------------|-------------|
| 0 - 10 KL   | Rs. 15      |
| 11 - 20 KL  | Rs. 20      |
| 21 - 30 KL  | Rs. 25      |
| Above 30 KL | Rs. 30      |

**Note:** 
- Minimum charge: Rs. 50
- Commercial connections: 20% extra charge
- KL = Kiloliter (1000 liters)

## Sample Data (Optional)

```sql
INSERT INTO connections VALUES (1, 'Sharma Family', '123 Main Street', 'Domestic', 15, 250.00);
INSERT INTO connections VALUES (2, 'Royal Hotel', '45 Park Road', 'Commercial', 50, 1680.00);
INSERT INTO connections VALUES (3, 'Kumar House', '78 Lake View', 'Domestic', 8, 120.00);
```

