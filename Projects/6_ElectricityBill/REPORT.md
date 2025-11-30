# ELECTRICITY BILL MANAGEMENT SYSTEM

## PROJECT REPORT

**For AISSCE 2025 Examination**  
As a part of the Informatics Practices Course (065)

---

## ABSTRACT

This project is an Electricity Bill Management System developed using Python and MySQL. It helps electricity boards manage consumer accounts, record meter readings, and generate bills. The system supports two categories - Domestic and Commercial, each with different slab-based tariff rates. Bills include energy charges, fixed charges, and electricity duty (5%). The system calculates units consumed from meter readings and applies appropriate rates automatically.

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

### Database: `electricity_db`

### Table: `consumers`

| Column          | Data Type    | Constraint  | Description          |
|-----------------|--------------|-------------|----------------------|
| consumer_id     | INT          | PRIMARY KEY | Consumer number      |
| name            | VARCHAR(50)  |             | Consumer name        |
| address         | VARCHAR(100) |             | Address              |
| category        | VARCHAR(20)  |             | Domestic/Commercial  |
| prev_reading    | INT          |             | Previous meter reading|
| current_reading | INT          |             | Current meter reading|
| bill            | FLOAT        |             | Total bill amount    |

### SQL to Create Table:
```sql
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

---

## KEY CODE SNIPPETS

### Calculate Units Consumed
```python
units = current_reading - prev_reading
```

### Slab-Based Calculation (Domestic)
```python
if units <= 100:
    bill = units * 3.50
elif units <= 200:
    bill = 100 * 3.50 + (units - 100) * 4.50
elif units <= 500:
    bill = 100 * 3.50 + 100 * 4.50 + (units - 200) * 6.00
else:
    bill = 350 + 450 + 1800 + (units - 500) * 7.50
```

### Add Fixed Charge and Duty
```python
fixed_charge = 50 if category == 'domestic' else 100
duty = bill * 0.05  # 5% electricity duty
total = bill + fixed_charge + duty
```

---

## RATE STRUCTURE

### Domestic Tariff
| Slab (Units) | Rate/Unit |
|--------------|-----------|
| 0 - 100      | Rs. 3.50  |
| 101 - 200    | Rs. 4.50  |
| 201 - 500    | Rs. 6.00  |
| 500+         | Rs. 7.50  |

### Commercial Tariff
| Slab (Units) | Rate/Unit |
|--------------|-----------|
| 0 - 100      | Rs. 5.50  |
| 101 - 300    | Rs. 7.00  |
| 300+         | Rs. 8.50  |

### Additional Charges
- Fixed Charge: Rs. 50 (Domestic) / Rs. 100 (Commercial)
- Electricity Duty: 5%

---

## FEATURES

1. **Add Consumer** - Register new electricity connection
2. **Search Consumer** - Find by consumer ID
3. **Display All** - View all consumers
4. **Record Reading** - Enter meter reading, auto-calculate bill
5. **Generate Bill** - Print formatted electricity bill
6. **Update Consumer** - Modify consumer details
7. **Delete Consumer** - Remove consumer
8. **Bill Graph** - Visual chart of all bills

---

## BIBLIOGRAPHY

1. NCERT Informatics Practices Textbook Class XII
2. Python Documentation - https://docs.python.org
3. MySQL Documentation - https://dev.mysql.com/doc
4. pymysql Documentation - https://pymysql.readthedocs.io
5. matplotlib Documentation - https://matplotlib.org/stable/contents.html

