# WATER CONNECTION BILLING SYSTEM

## PROJECT REPORT

**For AISSCE 2025 Examination**  
As a part of the Informatics Practices Course (065)

---

## ABSTRACT

This project is a Water Connection Billing System developed using Python and MySQL. It helps water supply departments manage customer connections and generate bills based on water consumption. The system supports two types of connections - Domestic and Commercial, with commercial users paying 20% extra. Bills are calculated using a slab-based rate structure where higher consumption leads to higher per-unit charges.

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

### Database: `water_db`

### Table: `connections`

| Column    | Data Type    | Constraint  | Description              |
|-----------|--------------|-------------|--------------------------|
| conn_id   | INT          | PRIMARY KEY | Connection ID            |
| name      | VARCHAR(50)  |             | Customer name            |
| address   | VARCHAR(100) |             | Customer address         |
| conn_type | VARCHAR(20)  |             | Domestic/Commercial      |
| units     | FLOAT        |             | Water consumed (KL)      |
| bill      | FLOAT        |             | Bill amount              |

### SQL to Create Table:
```sql
CREATE TABLE connections (
    conn_id INT PRIMARY KEY,
    name VARCHAR(50),
    address VARCHAR(100),
    conn_type VARCHAR(20),
    units FLOAT,
    bill FLOAT
);
```

---

## KEY CODE SNIPPETS

### Slab-Based Bill Calculation
```python
def calculate_bill(units):
    if units <= 10:
        bill = units * 15           # Rs. 15/KL
    elif units <= 20:
        bill = 10 * 15 + (units - 10) * 20   # Rs. 20/KL
    elif units <= 30:
        bill = 150 + 200 + (units - 20) * 25  # Rs. 25/KL
    else:
        bill = 150 + 200 + 250 + (units - 30) * 30  # Rs. 30/KL
    return max(bill, 50)  # Minimum Rs. 50
```

### Commercial Extra Charge
```python
if data[0][3].lower() == 'commercial':
    bill = bill * 1.20  # 20% extra for commercial
```

### Record Usage and Update Bill
```python
sql = "UPDATE connections SET units=%s, bill=%s WHERE conn_id=%s"
cursor.execute(sql, (units, bill, conn_id))
conn.commit()
```

---

## RATE STRUCTURE

| Consumption Slab | Rate per KL |
|-----------------|-------------|
| 0 - 10 KL       | Rs. 15      |
| 11 - 20 KL      | Rs. 20      |
| 21 - 30 KL      | Rs. 25      |
| Above 30 KL     | Rs. 30      |

- Minimum Charge: Rs. 50
- Commercial Surcharge: 20%

---

## FEATURES

1. **Add Connection** - Register new water connection
2. **Search Connection** - Find by connection ID
3. **Display All** - View all connections
4. **Record Usage** - Enter consumption, auto-calculate bill
5. **Generate Bill** - Print formatted water bill
6. **Update Connection** - Modify customer details
7. **Delete Connection** - Remove connection
8. **Bill Graph** - Visual chart of all bills

---

## BIBLIOGRAPHY

1. NCERT Informatics Practices Textbook Class XII
2. Python Documentation - https://docs.python.org
3. MySQL Documentation - https://dev.mysql.com/doc
4. pymysql Documentation - https://pymysql.readthedocs.io
5. matplotlib Documentation - https://matplotlib.org/stable/contents.html

