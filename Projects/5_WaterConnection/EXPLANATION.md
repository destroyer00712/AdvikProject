# Water Connection Billing System - Code Explanation

## What Does This Program Do?

This program helps a water supply department manage water connections and generate bills. You can register new connections (domestic or commercial), record how much water each customer used, and automatically calculate their bill based on usage. Commercial users pay 20% more than domestic users.

---

## How the Code Works (Step by Step)

### 1. Understanding the Rate Structure

```python
RATE_PER_KL = 15.0  # Base rate per kiloliter
MIN_CHARGE = 50.0   # Minimum bill amount
```

**Simple Explanation:**  
Water is measured in kiloliters (KL). 1 KL = 1000 liters. The base rate is Rs. 15 per KL, and even if you use very little water, you must pay at least Rs. 50.

---

### 2. Calculating the Bill (Slab System)

```python
def calculate_bill(units):
    if units <= 10:
        bill = units * 15           # Rs. 15 per KL
    elif units <= 20:
        bill = 10 * 15 + (units - 10) * 20   # Next 10 KL at Rs. 20
    elif units <= 30:
        bill = 150 + 200 + (units - 20) * 25  # Next 10 KL at Rs. 25
    else:
        bill = 150 + 200 + 250 + (units - 30) * 30  # Above 30 at Rs. 30
    
    return max(bill, MIN_CHARGE)
```

**Simple Explanation:**  
The more water you use, the more you pay per unit. This is called a "slab system":
- First 10 KL: Rs. 15 each
- Next 10 KL (11-20): Rs. 20 each
- Next 10 KL (21-30): Rs. 25 each
- Above 30 KL: Rs. 30 each

Example: If you use 25 KL:
- First 10 KL = 10 × 15 = Rs. 150
- Next 10 KL = 10 × 20 = Rs. 200
- Remaining 5 KL = 5 × 25 = Rs. 125
- Total = Rs. 475

---

### 3. Adding a New Connection

```python
def add_connection():
    conn_id = int(input("Enter Connection ID: "))
    name = input("Enter Customer Name: ")
    address = input("Enter Address: ")
    conn_type = input("Enter Connection Type (Domestic/Commercial): ")
    
    sql = "INSERT INTO connections VALUES (%s, %s, %s, %s, 0, 0)"
    cursor.execute(sql, (conn_id, name, address, conn_type))
```

**Simple Explanation:**  
When a new house or shop wants water connection, we register them. We note their ID, name, address, and whether it's for home (Domestic) or business (Commercial). Initially, usage and bill are set to 0.

---

### 4. Recording Water Usage

```python
def record_usage():
    units = float(input("Enter water consumed (in KL): "))
    bill = calculate_bill(units)
    
    # Commercial gets 20% extra charge
    if data[0][3].lower() == 'commercial':
        bill = bill * 1.20
    
    sql = "UPDATE connections SET units=%s, bill=%s WHERE conn_id=%s"
    cursor.execute(sql, (units, bill, conn_id))
```

**Simple Explanation:**  
Every month, the meter reader notes how much water was used. We enter this in KL. The program:
1. Calculates bill using slab rates
2. If it's a commercial connection, adds 20% extra
3. Saves the usage and bill amount

---

### 5. Generating a Bill

```python
def generate_bill():
    print("="*45)
    print("       WATER SUPPLY BILL")
    print("="*45)
    print(f"Connection ID   : {data[0][0]}")
    print(f"Customer Name   : {data[0][1]}")
    print(f"Units Consumed  : {data[0][4]} KL")
    print(f"TOTAL AMOUNT    : Rs. {data[0][5]:.2f}")
    print("="*45)
```

**Simple Explanation:**  
This prints a nice water bill showing customer details, how much water they used, and the total amount to pay. It's like the bill you get at home.

---

### 6. The Graph

```python
def show_graph():
    plt.bar(names, bills, color='cyan')
    plt.xlabel('Customer Name')
    plt.ylabel('Bill Amount (Rs.)')
    plt.title('Water Bill Report')
    plt.show()
```

**Simple Explanation:**  
This creates a bar chart in cyan color showing all customers and their bill amounts. It helps visualize who's paying how much.

---

## Key Points to Remember for Viva

1. **KL = Kiloliter** = 1000 liters
2. **Slab system** - Higher usage = Higher rate per unit
3. **Commercial pays 20% more** - multiply by 1.20
4. **Minimum charge** is Rs. 50 even for zero usage
5. **max(bill, 50)** ensures bill is never below Rs. 50
6. **conn_type** distinguishes between Domestic and Commercial
7. Usage and bill are updated together when recording usage

