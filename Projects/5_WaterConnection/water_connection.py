"""
Water Connection Billing System
Class XII - Informatics Practices Project
Python + MySQL using pymysql
"""

import pymysql
import matplotlib.pyplot as plt

# Database connection settings
HOST = 'localhost'
USER = 'root'
PASSWORD = 'Ashagana2014'
DATABASE = 'water_db'

# Rate per 1000 liters (kiloliter)
RATE_PER_KL = 15.0
MIN_CHARGE = 50.0

def connect_db():
    """Connect to the MySQL database"""
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)

def calculate_bill(units):
    """Calculate water bill based on usage"""
    if units <= 10:
        bill = units * RATE_PER_KL
    elif units <= 20:
        bill = 10 * RATE_PER_KL + (units - 10) * 20
    elif units <= 30:
        bill = 10 * RATE_PER_KL + 10 * 20 + (units - 20) * 25
    else:
        bill = 10 * RATE_PER_KL + 10 * 20 + 10 * 25 + (units - 30) * 30
    
    return max(bill, MIN_CHARGE)  # Minimum charge applies

def add_connection():
    """Add a new water connection"""
    conn = connect_db()
    cursor = conn.cursor()
    
    conn_id = int(input("Enter Connection ID: "))
    name = input("Enter Customer Name: ")
    address = input("Enter Address: ")
    conn_type = input("Enter Connection Type (Domestic/Commercial): ")
    
    sql = "INSERT INTO connections VALUES (%s, %s, %s, %s, 0, 0)"
    cursor.execute(sql, (conn_id, name, address, conn_type))
    
    print("Water connection added successfully!")
    conn.commit()
    conn.close()

def search_connection():
    """Search for a connection by ID"""
    conn = connect_db()
    cursor = conn.cursor()
    
    conn_id = int(input("Enter Connection ID to search: "))
    sql = "SELECT * FROM connections WHERE conn_id = %s"
    cursor.execute(sql, (conn_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Connection ID {conn_id} not found.")
    else:
        print(f"\nConnection ID: {data[0][0]}")
        print(f"Customer Name: {data[0][1]}")
        print(f"Address: {data[0][2]}")
        print(f"Connection Type: {data[0][3]}")
        print(f"Units Consumed: {data[0][4]} KL")
        print(f"Last Bill: Rs. {data[0][5]}")
    
    conn.close()

def display_all():
    """Display all connections"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM connections"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No connections found.")
    else:
        print("\n" + "="*80)
        print(f"{'ID':<8}{'Name':<20}{'Type':<12}{'Units':<10}{'Bill':<12}")
        print("="*80)
        for row in data:
            print(f"{row[0]:<8}{row[1]:<20}{row[3]:<12}{row[4]:<10}Rs.{row[5]:<10}")
        print("="*80)
    
    conn.close()

def record_usage():
    """Record water usage and calculate bill"""
    conn = connect_db()
    cursor = conn.cursor()
    
    conn_id = int(input("Enter Connection ID: "))
    sql = "SELECT * FROM connections WHERE conn_id = %s"
    cursor.execute(sql, (conn_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Connection ID {conn_id} not found.")
    else:
        units = float(input("Enter water consumed (in KL): "))
        bill = calculate_bill(units)
        
        # Commercial connections have 20% extra charge
        if data[0][3].lower() == 'commercial':
            bill = bill * 1.20
        
        sql = "UPDATE connections SET units=%s, bill=%s WHERE conn_id=%s"
        cursor.execute(sql, (units, bill, conn_id))
        
        print(f"\nUsage recorded: {units} KL")
        print(f"Bill Amount: Rs. {bill:.2f}")
        conn.commit()
    
    conn.close()

def generate_bill():
    """Generate a formatted water bill"""
    conn = connect_db()
    cursor = conn.cursor()
    
    conn_id = int(input("Enter Connection ID to generate bill: "))
    sql = "SELECT * FROM connections WHERE conn_id = %s"
    cursor.execute(sql, (conn_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Connection ID {conn_id} not found.")
    else:
        print("\n" + "="*45)
        print("       WATER SUPPLY BILL")
        print("="*45)
        print(f"Connection ID   : {data[0][0]}")
        print(f"Customer Name   : {data[0][1]}")
        print(f"Address         : {data[0][2]}")
        print(f"Connection Type : {data[0][3]}")
        print("-"*45)
        print(f"Units Consumed  : {data[0][4]} KL")
        print("-"*45)
        print(f"TOTAL AMOUNT    : Rs. {data[0][5]:.2f}")
        print("="*45)
        print("  Pay before due date to avoid penalty")
        print("="*45)
    
    conn.close()

def update_connection():
    """Update connection details"""
    conn = connect_db()
    cursor = conn.cursor()
    
    conn_id = int(input("Enter Connection ID to update: "))
    sql = "SELECT * FROM connections WHERE conn_id = %s"
    cursor.execute(sql, (conn_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Connection ID {conn_id} not found.")
    else:
        print(f"\nCurrent: Name={data[0][1]}, Address={data[0][2]}, Type={data[0][3]}")
        
        name = input("Enter new Name: ")
        address = input("Enter new Address: ")
        conn_type = input("Enter new Type (Domestic/Commercial): ")
        
        sql = "UPDATE connections SET name=%s, address=%s, conn_type=%s WHERE conn_id=%s"
        cursor.execute(sql, (name, address, conn_type, conn_id))
        print("Connection updated successfully!")
        conn.commit()
    
    conn.close()

def delete_connection():
    """Delete a connection"""
    conn = connect_db()
    cursor = conn.cursor()
    
    conn_id = int(input("Enter Connection ID to delete: "))
    sql = "SELECT * FROM connections WHERE conn_id = %s"
    cursor.execute(sql, (conn_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Connection ID {conn_id} not found.")
    else:
        sql = "DELETE FROM connections WHERE conn_id = %s"
        cursor.execute(sql, (conn_id,))
        print("Connection deleted successfully!")
        conn.commit()
    
    conn.close()

def show_graph():
    """Display a bar graph of water bills"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT name, bill FROM connections"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No data to display.")
    else:
        names = [row[0] for row in data]
        bills = [row[1] for row in data]
        
        plt.bar(names, bills, color='cyan')
        plt.xlabel('Customer Name')
        plt.ylabel('Bill Amount (Rs.)')
        plt.title('Water Bill Report')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    conn.close()

# Main Menu
print("\n" + "="*45)
print("   WATER CONNECTION BILLING SYSTEM")
print("="*45)

while True:
    print("\n1. Add New Connection")
    print("2. Search Connection")
    print("3. Display All Connections")
    print("4. Record Water Usage")
    print("5. Generate Bill")
    print("6. Update Connection")
    print("7. Delete Connection")
    print("8. Show Bill Graph")
    print("9. Exit")
    
    choice = int(input("\nEnter your choice (1-9): "))
    
    if choice == 1:
        add_connection()
    elif choice == 2:
        search_connection()
    elif choice == 3:
        display_all()
    elif choice == 4:
        record_usage()
    elif choice == 5:
        generate_bill()
    elif choice == 6:
        update_connection()
    elif choice == 7:
        delete_connection()
    elif choice == 8:
        show_graph()
    elif choice == 9:
        print("Thank you for using Water Connection System!")
        break
    else:
        print("Invalid choice! Please enter 1-9.")

