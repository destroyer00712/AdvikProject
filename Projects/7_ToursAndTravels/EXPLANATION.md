# Tours and Travels Booking System - Code Explanation

## What Does This Program Do?

This program helps a travel agency manage tour packages and customer bookings. You can add different tour packages (like "Goa Beach Holiday" or "Kerala Backwaters"), let customers book these packages, track all bookings, and even cancel bookings if needed. It uses two tables - one for packages and one for bookings.

---

## How the Code Works (Step by Step)

### 1. Understanding the Two Tables

```
packages table:  Stores available tour packages
bookings table:  Stores customer bookings
```

**Simple Explanation:**  
Think of it like this:
- **Packages** = Menu of tours you offer (like a restaurant menu)
- **Bookings** = Orders that customers have placed

These two are connected - each booking refers to a package.

---

### 2. Adding a Tour Package

```python
def add_package():
    pkg_id = int(input("Enter Package ID: "))
    name = input("Enter Package Name: ")
    destination = input("Enter Destination: ")
    duration = int(input("Enter Duration (days): "))
    price = float(input("Enter Price per Person: "))
    
    sql = "INSERT INTO packages VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(sql, (pkg_id, name, destination, duration, price))
```

**Simple Explanation:**  
When the travel agency creates a new tour, we save:
- Package ID (unique number)
- Name (like "Goa Beach Holiday")
- Where it goes (destination)
- How many days
- Cost per person

---

### 3. Booking a Tour

```python
def book_tour():
    # First show available packages
    display_packages()
    
    # Get booking details
    pkg_id = int(input("Enter Package ID to book: "))
    cust_name = input("Enter Customer Name: ")
    num_persons = int(input("Enter Number of Persons: "))
    
    # Calculate total cost
    total_cost = pkg_data[0][4] * num_persons
    
    # Save booking
    sql = "INSERT INTO bookings VALUES (%s, %s, %s, %s, %s, %s, 'Confirmed')"
```

**Simple Explanation:**  
When a customer wants to book:
1. We show them all available packages
2. They pick one
3. We note their name, phone, and how many people
4. Calculate total (price × number of people)
5. Save the booking with status "Confirmed"

---

### 4. Calculating Total Cost

```python
total_cost = price_per_person * num_persons
```

**Simple Explanation:**  
If a package costs Rs. 15,000 per person and 3 people are going:
Total = 15,000 × 3 = Rs. 45,000

---

### 5. Searching for a Booking

```python
def search_booking():
    sql = """SELECT b.*, p.name, p.destination, p.duration 
             FROM bookings b 
             JOIN packages p ON b.pkg_id = p.pkg_id 
             WHERE b.booking_id = %s"""
```

**Simple Explanation:**  
When we search for a booking, we need info from BOTH tables:
- From bookings: customer name, phone, number of persons, cost
- From packages: package name, destination, duration

The **JOIN** combines data from both tables using the package ID that connects them.

---

### 6. Cancelling a Booking

```python
def cancel_booking():
    # Check if booking exists
    if data[0][6] == 'Cancelled':
        print("This booking is already cancelled.")
    else:
        sql = "UPDATE bookings SET status = 'Cancelled' WHERE booking_id = %s"
        cursor.execute(sql, (booking_id,))
        print("Booking cancelled successfully!")
```

**Simple Explanation:**  
We don't delete the booking (for records). Instead:
1. Check if it's already cancelled
2. If not, change the status to "Cancelled"
3. The record stays, but marked as cancelled

---

### 7. Displaying All Bookings

```python
def display_all_bookings():
    sql = """SELECT b.booking_id, b.cust_name, p.name, b.num_persons, b.total_cost, b.status 
             FROM bookings b 
             JOIN packages p ON b.pkg_id = p.pkg_id"""
```

**Simple Explanation:**  
This shows a list of all bookings with:
- Booking ID
- Customer name
- Which package they booked
- How many people
- Total cost
- Status (Confirmed/Cancelled)

We use JOIN again to get the package name from the packages table.

---

### 8. The Graph

```python
def show_graph():
    plt.bar(names, prices, color='orange')
    plt.xlabel('Package Name')
    plt.ylabel('Price per Person (Rs.)')
    plt.title('Tour Package Prices')
    plt.show()
```

**Simple Explanation:**  
This creates an orange bar chart showing all packages and their prices. Helps customers compare which package fits their budget.

---

## Understanding the JOIN

```sql
SELECT b.*, p.name FROM bookings b JOIN packages p ON b.pkg_id = p.pkg_id
```

**Simple Explanation:**  
- `b` is a short name for bookings table
- `p` is a short name for packages table
- `JOIN` connects them where package ID matches in both
- This way, for each booking, we can show the package name

---

## Key Points to Remember for Viva

1. **Two tables**: packages (menu) and bookings (orders)
2. **FOREIGN KEY** - pkg_id in bookings refers to packages table
3. **Total cost = Price × Number of persons**
4. **Status** can be "Confirmed" or "Cancelled"
5. **JOIN** is used to combine data from both tables
6. We use **aliases** (b for bookings, p for packages) to shorten queries
7. Cancellation doesn't delete - just changes status
8. **pkg_id** connects bookings to their package

