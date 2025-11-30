"""
Tours and Travels Booking System
Class XII - Informatics Practices Project
Python + MySQL using pymysql
"""

import pymysql
import matplotlib.pyplot as plt

# Database connection settings
HOST = 'localhost'
USER = 'root'
PASSWORD = 'Ashagana2014'
DATABASE = 'tours_db'

def connect_db():
    """Connect to the MySQL database"""
    return pymysql.connect(host=HOST, user=USER, password=PASSWORD, database=DATABASE)

def add_package():
    """Add a new tour package"""
    conn = connect_db()
    cursor = conn.cursor()
    
    pkg_id = int(input("Enter Package ID: "))
    name = input("Enter Package Name: ")
    destination = input("Enter Destination: ")
    duration = int(input("Enter Duration (days): "))
    price = float(input("Enter Price per Person: "))
    
    sql = "INSERT INTO packages VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(sql, (pkg_id, name, destination, duration, price))
    
    print("Tour package added successfully!")
    conn.commit()
    conn.close()

def display_packages():
    """Display all available tour packages"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT * FROM packages"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No packages available.")
    else:
        print("\n" + "="*75)
        print(f"{'ID':<6}{'Package Name':<25}{'Destination':<20}{'Days':<8}{'Price':<12}")
        print("="*75)
        for row in data:
            print(f"{row[0]:<6}{row[1]:<25}{row[2]:<20}{row[3]:<8}Rs.{row[4]:<10}")
        print("="*75)
    
    conn.close()

def book_tour():
    """Book a tour package"""
    conn = connect_db()
    cursor = conn.cursor()
    
    # Show available packages
    print("\nAvailable Packages:")
    display_packages()
    
    booking_id = int(input("\nEnter Booking ID: "))
    pkg_id = int(input("Enter Package ID to book: "))
    
    # Check if package exists
    sql = "SELECT * FROM packages WHERE pkg_id = %s"
    cursor.execute(sql, (pkg_id,))
    pkg_data = cursor.fetchall()
    
    if len(pkg_data) == 0:
        print(f"Package ID {pkg_id} not found.")
    else:
        cust_name = input("Enter Customer Name: ")
        phone = input("Enter Phone Number: ")
        num_persons = int(input("Enter Number of Persons: "))
        
        total_cost = pkg_data[0][4] * num_persons
        
        sql = "INSERT INTO bookings VALUES (%s, %s, %s, %s, %s, %s, 'Confirmed')"
        cursor.execute(sql, (booking_id, pkg_id, cust_name, phone, num_persons, total_cost))
        
        print(f"\nBooking Confirmed!")
        print(f"Package: {pkg_data[0][1]}")
        print(f"Destination: {pkg_data[0][2]}")
        print(f"Duration: {pkg_data[0][3]} days")
        print(f"Persons: {num_persons}")
        print(f"Total Cost: Rs. {total_cost}")
        conn.commit()
    
    conn.close()

def search_booking():
    """Search for a booking by ID"""
    conn = connect_db()
    cursor = conn.cursor()
    
    booking_id = int(input("Enter Booking ID to search: "))
    sql = """SELECT b.*, p.name, p.destination, p.duration 
             FROM bookings b 
             JOIN packages p ON b.pkg_id = p.pkg_id 
             WHERE b.booking_id = %s"""
    cursor.execute(sql, (booking_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Booking ID {booking_id} not found.")
    else:
        print(f"\nBooking ID: {data[0][0]}")
        print(f"Package: {data[0][7]} ({data[0][8]})")
        print(f"Duration: {data[0][9]} days")
        print(f"Customer: {data[0][2]}")
        print(f"Phone: {data[0][3]}")
        print(f"Persons: {data[0][4]}")
        print(f"Total Cost: Rs. {data[0][5]}")
        print(f"Status: {data[0][6]}")
    
    conn.close()

def display_all_bookings():
    """Display all bookings"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = """SELECT b.booking_id, b.cust_name, p.name, b.num_persons, b.total_cost, b.status 
             FROM bookings b 
             JOIN packages p ON b.pkg_id = p.pkg_id"""
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No bookings found.")
    else:
        print("\n" + "="*85)
        print(f"{'ID':<8}{'Customer':<20}{'Package':<25}{'Persons':<10}{'Cost':<12}{'Status':<10}")
        print("="*85)
        for row in data:
            print(f"{row[0]:<8}{row[1]:<20}{row[2]:<25}{row[3]:<10}Rs.{row[4]:<10}{row[5]:<10}")
        print("="*85)
    
    conn.close()

def cancel_booking():
    """Cancel a booking"""
    conn = connect_db()
    cursor = conn.cursor()
    
    booking_id = int(input("Enter Booking ID to cancel: "))
    sql = "SELECT * FROM bookings WHERE booking_id = %s"
    cursor.execute(sql, (booking_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Booking ID {booking_id} not found.")
    elif data[0][6] == 'Cancelled':
        print("This booking is already cancelled.")
    else:
        sql = "UPDATE bookings SET status = 'Cancelled' WHERE booking_id = %s"
        cursor.execute(sql, (booking_id,))
        print("Booking cancelled successfully!")
        print("Refund will be processed within 7 working days.")
        conn.commit()
    
    conn.close()

def update_package():
    """Update package details"""
    conn = connect_db()
    cursor = conn.cursor()
    
    pkg_id = int(input("Enter Package ID to update: "))
    sql = "SELECT * FROM packages WHERE pkg_id = %s"
    cursor.execute(sql, (pkg_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Package ID {pkg_id} not found.")
    else:
        print(f"\nCurrent: {data[0][1]}, {data[0][2]}, {data[0][3]} days, Rs.{data[0][4]}")
        
        name = input("Enter new Package Name: ")
        destination = input("Enter new Destination: ")
        duration = int(input("Enter new Duration (days): "))
        price = float(input("Enter new Price: "))
        
        sql = "UPDATE packages SET name=%s, destination=%s, duration=%s, price=%s WHERE pkg_id=%s"
        cursor.execute(sql, (name, destination, duration, price, pkg_id))
        print("Package updated successfully!")
        conn.commit()
    
    conn.close()

def delete_package():
    """Delete a package"""
    conn = connect_db()
    cursor = conn.cursor()
    
    pkg_id = int(input("Enter Package ID to delete: "))
    sql = "SELECT * FROM packages WHERE pkg_id = %s"
    cursor.execute(sql, (pkg_id,))
    
    data = cursor.fetchall()
    if len(data) == 0:
        print(f"Package ID {pkg_id} not found.")
    else:
        sql = "DELETE FROM packages WHERE pkg_id = %s"
        cursor.execute(sql, (pkg_id,))
        print("Package deleted successfully!")
        conn.commit()
    
    conn.close()

def show_graph():
    """Display a bar graph of package prices"""
    conn = connect_db()
    cursor = conn.cursor()
    
    sql = "SELECT name, price FROM packages"
    cursor.execute(sql)
    
    data = cursor.fetchall()
    if len(data) == 0:
        print("No data to display.")
    else:
        names = [row[0][:15] for row in data]
        prices = [row[1] for row in data]
        
        plt.bar(names, prices, color='orange')
        plt.xlabel('Package Name')
        plt.ylabel('Price per Person (Rs.)')
        plt.title('Tour Package Prices')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    conn.close()

# Main Menu
print("\n" + "="*45)
print("   TOURS AND TRAVELS BOOKING SYSTEM")
print("="*45)

while True:
    print("\n1. Add Tour Package")
    print("2. Display All Packages")
    print("3. Book a Tour")
    print("4. Search Booking")
    print("5. Display All Bookings")
    print("6. Cancel Booking")
    print("7. Update Package")
    print("8. Delete Package")
    print("9. Show Package Prices Graph")
    print("10. Exit")
    
    choice = int(input("\nEnter your choice (1-10): "))
    
    if choice == 1:
        add_package()
    elif choice == 2:
        display_packages()
    elif choice == 3:
        book_tour()
    elif choice == 4:
        search_booking()
    elif choice == 5:
        display_all_bookings()
    elif choice == 6:
        cancel_booking()
    elif choice == 7:
        update_package()
    elif choice == 8:
        delete_package()
    elif choice == 9:
        show_graph()
    elif choice == 10:
        print("Thank you for using Tours and Travels System!")
        break
    else:
        print("Invalid choice! Please enter 1-10.")

