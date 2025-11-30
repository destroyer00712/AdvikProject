# TOURS AND TRAVELS BOOKING SYSTEM

## PROJECT REPORT

**For AISSCE 2025 Examination**  
As a part of the Informatics Practices Course (065)

---

## ABSTRACT

This project is a Tours and Travels Booking System developed using Python and MySQL. It helps travel agencies manage tour packages and customer bookings. The system maintains two related tables - packages (available tours) and bookings (customer reservations). Users can add tour packages, allow customers to book tours, view bookings, cancel reservations, and visualize package prices through graphs. The booking cost is automatically calculated based on package price and number of travelers.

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

### Database: `tours_db`

### Table 1: `packages`

| Column      | Data Type    | Constraint  | Description          |
|-------------|--------------|-------------|----------------------|
| pkg_id      | INT          | PRIMARY KEY | Package ID           |
| name        | VARCHAR(100) |             | Package name         |
| destination | VARCHAR(50)  |             | Tour destination     |
| duration    | INT          |             | Duration in days     |
| price       | FLOAT        |             | Price per person     |

### Table 2: `bookings`

| Column      | Data Type   | Constraint  | Description          |
|-------------|-------------|-------------|----------------------|
| booking_id  | INT         | PRIMARY KEY | Booking ID           |
| pkg_id      | INT         | FOREIGN KEY | References packages  |
| cust_name   | VARCHAR(50) |             | Customer name        |
| phone       | VARCHAR(15) |             | Phone number         |
| num_persons | INT         |             | Number of travelers  |
| total_cost  | FLOAT       |             | Total booking cost   |
| status      | VARCHAR(20) |             | Confirmed/Cancelled  |

### SQL to Create Tables:
```sql
CREATE TABLE packages (
    pkg_id INT PRIMARY KEY,
    name VARCHAR(100),
    destination VARCHAR(50),
    duration INT,
    price FLOAT
);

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

---

## KEY CODE SNIPPETS

### Calculate Total Booking Cost
```python
total_cost = pkg_data[0][4] * num_persons  # price × persons
```

### Book a Tour
```python
sql = "INSERT INTO bookings VALUES (%s, %s, %s, %s, %s, %s, 'Confirmed')"
cursor.execute(sql, (booking_id, pkg_id, cust_name, phone, num_persons, total_cost))
```

### JOIN Query for Booking Details
```python
sql = """SELECT b.*, p.name, p.destination 
         FROM bookings b 
         JOIN packages p ON b.pkg_id = p.pkg_id 
         WHERE b.booking_id = %s"""
```

### Cancel Booking
```python
sql = "UPDATE bookings SET status = 'Cancelled' WHERE booking_id = %s"
cursor.execute(sql, (booking_id,))
```

---

## FEATURES

1. **Add Package** - Create new tour packages
2. **Display Packages** - View all available tours
3. **Book Tour** - Reserve a package for customers
4. **Search Booking** - Find booking by ID
5. **Display Bookings** - View all reservations
6. **Cancel Booking** - Change status to cancelled
7. **Update Package** - Modify tour details
8. **Delete Package** - Remove a package
9. **Price Graph** - Compare package prices visually

---

## RELATIONSHIP BETWEEN TABLES

```
packages (1) -----> (Many) bookings
         ^                    |
         |____ pkg_id ________|
```

One package can have many bookings, but each booking is for only one package.

---

## BIBLIOGRAPHY

1. NCERT Informatics Practices Textbook Class XII
2. Python Documentation - https://docs.python.org
3. MySQL Documentation - https://dev.mysql.com/doc
4. pymysql Documentation - https://pymysql.readthedocs.io
5. matplotlib Documentation - https://matplotlib.org/stable/contents.html

