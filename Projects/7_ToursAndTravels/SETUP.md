# Tours and Travels Booking System - Setup Instructions

## Step 1: Install Python Dependencies

Open Command Prompt or Terminal and run:

```bash
pip install pymysql matplotlib
```

## Step 2: Setup MySQL Database

Open MySQL Command Line Client and run these commands:

```sql
-- Create the database
CREATE DATABASE tours_db;

-- Use the database
USE tours_db;

-- Create the packages table
CREATE TABLE packages (
    pkg_id INT PRIMARY KEY,
    name VARCHAR(100),
    destination VARCHAR(50),
    duration INT,
    price FLOAT
);

-- Create the bookings table
CREATE TABLE bookings (
    booking_id INT PRIMARY KEY,
    pkg_id INT,
    cust_name VARCHAR(50),
    phone VARCHAR(15),
    num_persons INT,
    total_cost FLOAT,
    status VARCHAR(20),
    FOREIGN KEY (pkg_id) REFERENCES packages(pkg_id)
);
```

## Step 3: Verify Table Creation

```sql
DESCRIBE packages;
```

You should see:
| Field       | Type         | Null | Key | Default | Extra |
|-------------|--------------|------|-----|---------|-------|
| pkg_id      | int          | NO   | PRI | NULL    |       |
| name        | varchar(100) | YES  |     | NULL    |       |
| destination | varchar(50)  | YES  |     | NULL    |       |
| duration    | int          | YES  |     | NULL    |       |
| price       | float        | YES  |     | NULL    |       |

```sql
DESCRIBE bookings;
```

You should see:
| Field       | Type        | Null | Key | Default | Extra |
|-------------|-------------|------|-----|---------|-------|
| booking_id  | int         | NO   | PRI | NULL    |       |
| pkg_id      | int         | YES  | MUL | NULL    |       |
| cust_name   | varchar(50) | YES  |     | NULL    |       |
| phone       | varchar(15) | YES  |     | NULL    |       |
| num_persons | int         | YES  |     | NULL    |       |
| total_cost  | float       | YES  |     | NULL    |       |
| status      | varchar(20) | YES  |     | NULL    |       |

## Step 4: Run the Program

```bash
python tours_travels.py
```

## Database Configuration

If your MySQL password is different, open `tours_travels.py` and change:

```python
PASSWORD = 'Ashagana2014'  # Change this to your password
```

## Sample Data (Optional)

### Add Sample Packages:
```sql
INSERT INTO packages VALUES (1, 'Kerala Backwaters', 'Kerala', 5, 15000);
INSERT INTO packages VALUES (2, 'Goa Beach Holiday', 'Goa', 4, 12000);
INSERT INTO packages VALUES (3, 'Himalayan Adventure', 'Manali', 7, 20000);
INSERT INTO packages VALUES (4, 'Rajasthan Heritage', 'Jaipur', 6, 18000);
INSERT INTO packages VALUES (5, 'Andaman Islands', 'Port Blair', 5, 25000);
```

### Add Sample Bookings:
```sql
INSERT INTO bookings VALUES (1, 1, 'Rahul Kumar', '9876543210', 2, 30000, 'Confirmed');
INSERT INTO bookings VALUES (2, 3, 'Priya Sharma', '9988776655', 4, 80000, 'Confirmed');
```

