"""
Electricity Bill Management System
Class XII - Informatics Practices Project
Python + MySQL using pymysql
"""

import pymysql
import matplotlib.pyplot as plt

# Database connection settings
HOST = 'localhost'
USER = 'root'
PASSWORD = 'Ashagana2014'
DATABASE = 'electricity_db'

def connect_db():
    """Connect to the MySQL database"""
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)

def calculate_bill(units, category):
    """Calculate electricity bill based on units and category"""
    if category.lower() == 'domestic':
        if units <= 100:
            bill = units * 3.50
        elif units <= 200:
            bill = 100 * 3.50 + (units - 100) * 4.50
        elif units <= 500:
            bill = 100 * 3.50 + 100 * 4.50 + (units - 200) * 6.00
        else:
            bill = 100 * 3.50 + 100 * 4.50 + 300 * 6.00 + (units - 500) * 7.50
    else:  # Commercial
        if units <= 100:
            bill = units * 5.50
        elif units <= 300:
            bill = 100 * 5.50 + (units - 100) * 7.00
        else:
            bill = 100 * 5.50 + 200 * 7.00 + (units - 300) * 8.50
    
    # Add fixed charges
    fixed_charge = 50 if category.lower() == 'domestic' else 100
    
    # Add electricity duty (5%)
    duty = bill * 0.05
    
    total = bill + fixed_charge + duty
    return round(total, 2)

def add_consumer():
    """Add a new electricity consumer"""
    conn = connect_db()
    cursor = conn.cursor()
    
    consumer_id = int(input("Enter Consumer ID: "))
    name = input("Enter Consumer Name: ")
    address = input("Enter Address: ")
    category = input("Enter Category (Domestic/Commercial): ")
    
    sql = "INSERT INTO consumers VALUES (%s, %s, %s, %s, 0, 0, 0)"
    cursor.execute(sql, (consumer_id, name, address, category))
    
    print("Consumer added successfully!")
    conn.commit()
    conn.close()

def search_consumer():
    """Search for a consumer by ID"""
    conn = connect_db()
    cursor = conn.cursor()
    
    consumer_id = int(input("Enter Consumer ID to search: "))
    sql = "SELECT * FROM consumers WHERE consumer_id = %s"
    cursor.execute(sql, (consumer_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Consumer ID {consumer_id} not found.")
    else:
        print(f"\nConsumer ID: {data[0][0]}")
        print(f"Name: {data[0][1]}")
        print(f"Address: {data[0][2]}")
        print(f"Category: {data[0][3]}")
        print(f"Previous Reading: {data[0][4]}")
        print(f"Current Reading: {data[0][5]}")
        print(f"Last Bill: Rs. {data[0][6]}")
    
    conn.close()

def display_all():
    """Display all consumers"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT consumer_id, name, category, current_reading - prev_reading as units, bill FROM consumers"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No consumers found.")
    else:
        print("\n" + "="*70)
        print(f"{'ID':<10}{'Name':<25}{'Category':<12}{'Units':<10}{'Bill':<12}")
        print("="*70)
        for row in data:
            units = row[3] if row[3] else 0
            print(f"{row[0]:<10}{row[1]:<25}{row[2]:<12}{units:<10}Rs.{row[4]:<10}")
        print("="*70)
    
    conn.close()

def record_reading():
    """Record meter reading and calculate bill"""
    conn = connect_db()
    cursor = conn.cursor()
    
    consumer_id = int(input("Enter Consumer ID: "))
    sql = "SELECT * FROM consumers WHERE consumer_id = %s"
    cursor.execute(sql, (consumer_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Consumer ID {consumer_id} not found.")
    else:
        print(f"Previous Reading: {data[0][4]}")
        current = int(input("Enter Current Meter Reading: "))
        
        if current < data[0][4]:
            print("Error: Current reading cannot be less than previous reading!")
        else:
            units = current - data[0][4]
            bill = calculate_bill(units, data[0][3])
            
            sql = "UPDATE consumers SET prev_reading=%s, current_reading=%s, bill=%s WHERE consumer_id=%s"
            cursor.execute(sql, (data[0][4], current, bill, consumer_id))
            
            print(f"\nUnits consumed: {units}")
            print(f"Bill Amount: Rs. {bill}")
            conn.commit()
    
    conn.close()

def generate_bill():
    """Generate a formatted electricity bill"""
    conn = connect_db()
    cursor = conn.cursor()
    
    consumer_id = int(input("Enter Consumer ID to generate bill: "))
    sql = "SELECT * FROM consumers WHERE consumer_id = %s"
    cursor.execute(sql, (consumer_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Consumer ID {consumer_id} not found.")
    else:
        units = data[0][5] - data[0][4]
        print("\n" + "="*50)
        print("         ELECTRICITY BILL")
        print("="*50)
        print(f"Consumer ID      : {data[0][0]}")
        print(f"Consumer Name    : {data[0][1]}")
        print(f"Address          : {data[0][2]}")
        print(f"Category         : {data[0][3]}")
        print("-"*50)
        print(f"Previous Reading : {data[0][4]}")
        print(f"Current Reading  : {data[0][5]}")
        print(f"Units Consumed   : {units}")
        print("-"*50)
        print(f"TOTAL AMOUNT     : Rs. {data[0][6]}")
        print("="*50)
        print("  (Includes Fixed Charge + 5% Electricity Duty)")
        print("="*50)
    
    conn.close()

def update_consumer():
    """Update consumer details"""
    conn = connect_db()
    cursor = conn.cursor()
    
    consumer_id = int(input("Enter Consumer ID to update: "))
    sql = "SELECT * FROM consumers WHERE consumer_id = %s"
    cursor.execute(sql, (consumer_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Consumer ID {consumer_id} not found.")
    else:
        print(f"\nCurrent: Name={data[0][1]}, Address={data[0][2]}, Category={data[0][3]}")
        
        name = input("Enter new Name: ")
        address = input("Enter new Address: ")
        category = input("Enter new Category (Domestic/Commercial): ")
        
        sql = "UPDATE consumers SET name=%s, address=%s, category=%s WHERE consumer_id=%s"
        cursor.execute(sql, (name, address, category, consumer_id))
        print("Consumer updated successfully!")
        conn.commit()
    
    conn.close()

def delete_consumer():
    """Delete a consumer"""
    conn = connect_db()
    cursor = conn.cursor()
    
    consumer_id = int(input("Enter Consumer ID to delete: "))
    sql = "SELECT * FROM consumers WHERE consumer_id = %s"
    cursor.execute(sql, (consumer_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Consumer ID {consumer_id} not found.")
    else:
        sql = "DELETE FROM consumers WHERE consumer_id = %s"
        cursor.execute(sql, (consumer_id,))
        print("Consumer deleted successfully!")
        conn.commit()
    
    conn.close()

def show_graph():
    """Display a bar graph of electricity bills"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT name, bill FROM consumers"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No data to display.")
    else:
        names = [row[0] for row in data]
        bills = [row[1] for row in data]
        
        plt.bar(names, bills, color='yellow', edgecolor='black')
        plt.xlabel('Consumer Name')
        plt.ylabel('Bill Amount (Rs.)')
        plt.title('Electricity Bill Report')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    conn.close()

# Main Menu
print("\n" + "="*45)
print("   ELECTRICITY BILL MANAGEMENT SYSTEM")
print("="*45)

while True:
    print("\n1. Add New Consumer")
    print("2. Search Consumer")
    print("3. Display All Consumers")
    print("4. Record Meter Reading")
    print("5. Generate Bill")
    print("6. Update Consumer")
    print("7. Delete Consumer")
    print("8. Show Bill Graph")
    print("9. Exit")
    
    choice = int(input("\nEnter your choice (1-9): "))
    
    if choice == 1:
        add_consumer()
    elif choice == 2:
        search_consumer()
    elif choice == 3:
        display_all()
    elif choice == 4:
        record_reading()
    elif choice == 5:
        generate_bill()
    elif choice == 6:
        update_consumer()
    elif choice == 7:
        delete_consumer()
    elif choice == 8:
        show_graph()
    elif choice == 9:
        print("Thank you for using Electricity Bill System!")
        break
    else:
        print("Invalid choice! Please enter 1-9.")

