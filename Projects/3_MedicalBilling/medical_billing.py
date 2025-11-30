"""
Medical Billing System
Class XII - Informatics Practices Project
Python + MySQL using pymysql
"""

import pymysql
import matplotlib.pyplot as plt

# Database connection settings
HOST = 'localhost'
USER = 'root'
PASSWORD = 'Ashagana2014'
DATABASE = 'medical_db'

def connect_db():
    """Connect to the MySQL database"""
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)

def add_patient():
    """Add a new patient record"""
    conn = connect_db()
    cursor = conn.cursor()
    
    patient_id = int(input("Enter Patient ID: "))
    name = input("Enter Patient Name: ")
    disease = input("Enter Disease/Diagnosis: ")
    doctor = input("Enter Doctor Name: ")
    bill_amount = float(input("Enter Bill Amount: "))
    
    sql = "INSERT INTO patients VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(sql, (patient_id, name, disease, doctor, bill_amount))
    
    print("Patient record added successfully!")
    conn.commit()
    conn.close()

def search_patient():
    """Search for a patient by ID"""
    conn = connect_db()
    cursor = conn.cursor()
    
    patient_id = int(input("Enter Patient ID to search: "))
    sql = "SELECT * FROM patients WHERE patient_id = %s"
    cursor.execute(sql, (patient_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Patient with ID {patient_id} not found.")
    else:
        print(f"\nPatient ID: {data[0][0]}")
        print(f"Name: {data[0][1]}")
        print(f"Disease: {data[0][2]}")
        print(f"Doctor: {data[0][3]}")
        print(f"Bill Amount: Rs. {data[0][4]}")
    
    conn.close()

def display_all_patients():
    """Display all patient records"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM patients"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No patient records found.")
    else:
        print("\n" + "="*80)
        print(f"{'ID':<8}{'Name':<20}{'Disease':<20}{'Doctor':<15}{'Bill':<12}")
        print("="*80)
        for row in data:
            print(f"{row[0]:<8}{row[1]:<20}{row[2]:<20}{row[3]:<15}Rs.{row[4]:<10}")
        print("="*80)
    
    conn.close()

def generate_bill():
    """Generate bill for a patient"""
    conn = connect_db()
    cursor = conn.cursor()
    
    patient_id = int(input("Enter Patient ID to generate bill: "))
    sql = "SELECT * FROM patients WHERE patient_id = %s"
    cursor.execute(sql, (patient_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Patient with ID {patient_id} not found.")
    else:
        print("\n" + "="*40)
        print("        MEDICAL BILL")
        print("="*40)
        print(f"Patient ID    : {data[0][0]}")
        print(f"Patient Name  : {data[0][1]}")
        print(f"Disease       : {data[0][2]}")
        print(f"Doctor        : Dr. {data[0][3]}")
        print("-"*40)
        print(f"Total Amount  : Rs. {data[0][4]}")
        print("="*40)
        print("      Thank you! Get well soon!")
        print("="*40)
    
    conn.close()

def update_patient():
    """Update patient record"""
    conn = connect_db()
    cursor = conn.cursor()
    
    patient_id = int(input("Enter Patient ID to update: "))
    sql = "SELECT * FROM patients WHERE patient_id = %s"
    cursor.execute(sql, (patient_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Patient with ID {patient_id} not found.")
    else:
        print(f"\nCurrent Details:")
        print(f"Name: {data[0][1]}, Disease: {data[0][2]}, Bill: Rs.{data[0][4]}")
        
        name = input("Enter new Name: ")
        disease = input("Enter new Disease: ")
        doctor = input("Enter new Doctor: ")
        bill = float(input("Enter new Bill Amount: "))
        
        sql = "UPDATE patients SET name=%s, disease=%s, doctor=%s, bill_amount=%s WHERE patient_id=%s"
        cursor.execute(sql, (name, disease, doctor, bill, patient_id))
        print("Patient record updated successfully!")
        conn.commit()
    
    conn.close()

def delete_patient():
    """Delete a patient record"""
    conn = connect_db()
    cursor = conn.cursor()
    
    patient_id = int(input("Enter Patient ID to delete: "))
    sql = "SELECT * FROM patients WHERE patient_id = %s"
    cursor.execute(sql, (patient_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Patient with ID {patient_id} not found.")
    else:
        sql = "DELETE FROM patients WHERE patient_id = %s"
        cursor.execute(sql, (patient_id,))
        print("Patient record deleted successfully!")
        conn.commit()
    
    conn.close()

def show_graph():
    """Display a bar graph of patient bills"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT name, bill_amount FROM patients"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No data to display.")
    else:
        names = [row[0] for row in data]
        bills = [row[1] for row in data]
        
        plt.bar(names, bills, color='red')
        plt.xlabel('Patient Name')
        plt.ylabel('Bill Amount (Rs.)')
        plt.title('Patient Billing Report')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    conn.close()

# Main Menu
print("\n" + "="*40)
print("   MEDICAL BILLING SYSTEM")
print("="*40)

while True:
    print("\n1. Add Patient Record")
    print("2. Search Patient")
    print("3. Display All Patients")
    print("4. Generate Bill")
    print("5. Update Patient Record")
    print("6. Delete Patient Record")
    print("7. Show Billing Graph")
    print("8. Exit")
    
    choice = int(input("\nEnter your choice (1-8): "))
    
    if choice == 1:
        add_patient()
    elif choice == 2:
        search_patient()
    elif choice == 3:
        display_all_patients()
    elif choice == 4:
        generate_bill()
    elif choice == 5:
        update_patient()
    elif choice == 6:
        delete_patient()
    elif choice == 7:
        show_graph()
    elif choice == 8:
        print("Thank you for using Medical Billing System!")
        break
    else:
        print("Invalid choice! Please enter 1-8.")
