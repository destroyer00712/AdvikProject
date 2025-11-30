# Medical Billing System - Code Explanation

## What Does This Program Do?

This program helps a hospital or clinic manage patient records and generate bills. You can add patient details, search for patients, generate printed bills, and see a graph of billing amounts. All data is stored in a MySQL database.

---

## How the Code Works (Step by Step)

### 1. Connecting to the Database

```python
def connect_db():
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)
```

**Simple Explanation:**  
This is like opening the hospital's computer system. We need to connect to the database before we can access any patient records.

---

### 2. Adding a New Patient

```python
def add_patient():
    patient_id = int(input("Enter Patient ID: "))
    name = input("Enter Patient Name: ")
    disease = input("Enter Disease/Diagnosis: ")
    doctor = input("Enter Doctor Name: ")
    bill_amount = float(input("Enter Bill Amount: "))
    
    sql = "INSERT INTO patients VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(sql, (patient_id, name, disease, doctor, bill_amount))
```

**Simple Explanation:**  
When a patient comes to the hospital, we create their record. We enter their ID, name, what they're suffering from, which doctor treated them, and how much the bill is. This gets saved in the database.

---

### 3. Searching for a Patient

```python
def search_patient():
    patient_id = int(input("Enter Patient ID to search: "))
    sql = "SELECT * FROM patients WHERE patient_id = %s"
    cursor.execute(sql, (patient_id,))
    data = cursor.fetchall()
```

**Simple Explanation:**  
If we want to find a patient's details, we search by their ID. The database finds the matching record and shows us all their information.

---

### 4. Generating a Bill

```python
def generate_bill():
    # Fetch patient data
    print("="*40)
    print("        MEDICAL BILL")
    print("="*40)
    print(f"Patient ID    : {data[0][0]}")
    print(f"Patient Name  : {data[0][1]}")
    print(f"Total Amount  : Rs. {data[0][4]}")
    print("="*40)
```

**Simple Explanation:**  
This creates a nice formatted bill for the patient. It shows their details and the total amount they need to pay. It's like printing a receipt at a shop.

---

### 5. Displaying All Patients

```python
def display_all_patients():
    sql = "SELECT * FROM patients"
    cursor.execute(sql)
    data = cursor.fetchall()
    for row in data:
        print(row)
```

**Simple Explanation:**  
This shows a list of all patients in the hospital's records. It's like opening a register and reading all entries one by one.

---

### 6. Updating Patient Record

```python
def update_patient():
    sql = "UPDATE patients SET name=%s, disease=%s, doctor=%s, bill_amount=%s WHERE patient_id=%s"
    cursor.execute(sql, (name, disease, doctor, bill, patient_id))
```

**Simple Explanation:**  
Sometimes we need to change patient details - maybe the diagnosis changed or the bill needs to be adjusted. This function finds the patient and updates their information.

---

### 7. Deleting a Patient

```python
def delete_patient():
    sql = "DELETE FROM patients WHERE patient_id = %s"
    cursor.execute(sql, (patient_id,))
```

**Simple Explanation:**  
If we need to remove a patient's record from the system (maybe duplicate entry or data cleanup), this function deletes it permanently.

---

### 8. Showing the Graph

```python
def show_graph():
    plt.bar(names, bills, color='red')
    plt.xlabel('Patient Name')
    plt.ylabel('Bill Amount (Rs.)')
    plt.title('Patient Billing Report')
    plt.show()
```

**Simple Explanation:**  
This creates a bar chart showing how much each patient was billed. It's useful for the hospital to see billing patterns visually.

---

## The Main Menu

```python
while True:
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_patient()
    # ... more options
    elif choice == 8:
        break
```

**Simple Explanation:**  
The program shows a menu with 8 options. You pick what you want to do, and it runs that function. It keeps running until you choose Exit (option 8).

---

## Key Points to Remember for Viva

1. **patient_id** is the PRIMARY KEY - each patient has unique ID
2. **bill_amount** is stored as FLOAT to handle decimals (like Rs. 150.50)
3. **Generate Bill** only displays data, doesn't change anything
4. We use **%s** as placeholders in SQL for safe data insertion
5. **commit()** is needed after INSERT, UPDATE, DELETE to save changes
6. The graph uses **matplotlib** library to create bar charts
