# MEDICAL BILLING SYSTEM

## PROJECT REPORT

**For AISSCE 2025 Examination**  
As a part of the Informatics Practices Course (065)

---

## ABSTRACT

This project is a Medical Billing System developed using Python and MySQL. It helps hospitals and clinics manage patient records and generate medical bills. The system stores patient information including their ID, name, disease/diagnosis, treating doctor, and bill amount. Users can add new patients, search records, generate formatted bills, update information, and view billing statistics through graphs.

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

### Database: `medical_db`

### Table: `patients`

| Column      | Data Type     | Constraint  | Description          |
|-------------|---------------|-------------|----------------------|
| patient_id  | INT           | PRIMARY KEY | Unique patient ID    |
| name        | VARCHAR(50)   |             | Patient name         |
| disease     | VARCHAR(100)  |             | Diagnosis            |
| doctor      | VARCHAR(50)   |             | Treating doctor      |
| bill_amount | FLOAT         |             | Total bill amount    |

### SQL to Create Table:
```sql
CREATE TABLE patients (
    patient_id INT PRIMARY KEY,
    name VARCHAR(50),
    disease VARCHAR(100),
    doctor VARCHAR(50),
    bill_amount FLOAT
);
```

---

## KEY CODE SNIPPETS

### Database Connection
```python
import pymysql

def connect_db():
    return pymysql.connect(
        host='localhost', 
        user='root', 
        password='Ashagana2014', 
        database='medical_db'
    )
```

### Generate Bill
```python
print("="*40)
print("        MEDICAL BILL")
print("="*40)
print(f"Patient ID    : {data[0][0]}")
print(f"Patient Name  : {data[0][1]}")
print(f"Disease       : {data[0][2]}")
print(f"Doctor        : Dr. {data[0][3]}")
print(f"Total Amount  : Rs. {data[0][4]}")
print("="*40)
```

### Insert Patient Record
```python
sql = "INSERT INTO patients VALUES (%s, %s, %s, %s, %s)"
cursor.execute(sql, (patient_id, name, disease, doctor, bill_amount))
conn.commit()
```

---

## FEATURES

1. **Add Patient** - Register new patient with details
2. **Search Patient** - Find patient by ID
3. **Display All** - View all patient records
4. **Generate Bill** - Print formatted bill
5. **Update Record** - Modify patient information
6. **Delete Record** - Remove patient from system
7. **Billing Graph** - Visual chart of patient bills

---

## BIBLIOGRAPHY

1. NCERT Informatics Practices Textbook Class XII
2. Python Documentation - https://docs.python.org
3. MySQL Documentation - https://dev.mysql.com/doc
4. pymysql Documentation - https://pymysql.readthedocs.io
5. matplotlib Documentation - https://matplotlib.org/stable/contents.html
