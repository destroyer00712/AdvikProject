# Electricity Bill Management System - Code Explanation

## What Does This Program Do?

This program helps an electricity board manage consumer accounts and generate electricity bills. It records meter readings, calculates bills based on units consumed (using slab rates), and adds extra charges like fixed charges and electricity duty. Domestic and commercial consumers have different rate structures.

---

## How the Code Works (Step by Step)

### 1. Understanding Units Consumed

```python
units = current_reading - prev_reading
```

**Simple Explanation:**  
Your electricity meter shows a number that keeps increasing. To find how much you used this month:
- Note today's reading (current)
- Subtract last month's reading (previous)
- The difference = units consumed

Example: If previous was 1000 and current is 1250, you used 250 units.

---

### 2. Calculating the Bill (Slab System)

```python
def calculate_bill(units, category):
    if category.lower() == 'domestic':
        if units <= 100:
            bill = units * 3.50
        elif units <= 200:
            bill = 100 * 3.50 + (units - 100) * 4.50
        # ... more slabs
    else:  # Commercial
        if units <= 100:
            bill = units * 5.50
        # ... different rates
    
    # Add fixed charge and 5% duty
    fixed_charge = 50 if category.lower() == 'domestic' else 100
    duty = bill * 0.05
    total = bill + fixed_charge + duty
```

**Simple Explanation:**  
Like income tax slabs, electricity also has slabs:
- First 100 units are cheapest
- Next units cost more
- Commercial users pay more than domestic

Then we add:
- Fixed charge (Rs. 50 for homes, Rs. 100 for businesses)
- 5% electricity duty (government tax)

---

### 3. Adding a Consumer

```python
def add_consumer():
    consumer_id = int(input("Enter Consumer ID: "))
    name = input("Enter Consumer Name: ")
    category = input("Enter Category (Domestic/Commercial): ")
    
    sql = "INSERT INTO consumers VALUES (%s, %s, %s, %s, 0, 0, 0)"
    cursor.execute(sql, (consumer_id, name, address, category))
```

**Simple Explanation:**  
When someone gets a new electricity connection, we register them with an ID, name, address, and type (home or business). Initially, readings and bill are 0.

---

### 4. Recording Meter Reading

```python
def record_reading():
    print(f"Previous Reading: {data[0][4]}")
    current = int(input("Enter Current Meter Reading: "))
    
    if current < data[0][4]:
        print("Error: Current reading cannot be less than previous!")
    else:
        units = current - data[0][4]
        bill = calculate_bill(units, data[0][3])
        
        sql = "UPDATE consumers SET prev_reading=%s, current_reading=%s, bill=%s"
        cursor.execute(sql, (prev, current, bill, consumer_id))
```

**Simple Explanation:**  
Every month, someone reads the meter. We:
1. Show the previous reading
2. Ask for current reading
3. Check it's not less than previous (can't go backwards!)
4. Calculate units used
5. Calculate bill
6. Save everything

---

### 5. Generating the Bill

```python
def generate_bill():
    units = data[0][5] - data[0][4]  # current - previous
    print("="*50)
    print("         ELECTRICITY BILL")
    print("="*50)
    print(f"Consumer Name    : {data[0][1]}")
    print(f"Previous Reading : {data[0][4]}")
    print(f"Current Reading  : {data[0][5]}")
    print(f"Units Consumed   : {units}")
    print(f"TOTAL AMOUNT     : Rs. {data[0][6]}")
```

**Simple Explanation:**  
This prints a nice electricity bill showing all details - who the consumer is, meter readings, units used, and total amount to pay. It's like the bill that comes to your home every month.

---

### 6. The Graph

```python
def show_graph():
    plt.bar(names, bills, color='yellow', edgecolor='black')
    plt.xlabel('Consumer Name')
    plt.ylabel('Bill Amount (Rs.)')
    plt.title('Electricity Bill Report')
    plt.show()
```

**Simple Explanation:**  
This creates a yellow bar chart showing all consumers and their bill amounts. Good for comparing who uses more electricity.

---

## Bill Calculation Example

For a domestic consumer using 250 units:
- First 100 units: 100 × 3.50 = Rs. 350
- Next 100 units: 100 × 4.50 = Rs. 450
- Remaining 50 units: 50 × 6.00 = Rs. 300
- Energy Charges = Rs. 1100
- Fixed Charge = Rs. 50
- Electricity Duty (5%) = Rs. 55
- **Total = Rs. 1205**

---

## Key Points to Remember for Viva

1. **Units = Current Reading - Previous Reading**
2. **Slab system** - Different rates for different usage ranges
3. **Commercial rates are higher** than domestic
4. **Fixed charge** - Pay even if you use 0 units
5. **Electricity Duty** - 5% government tax
6. Current reading must be >= previous reading
7. The bill includes: Energy charges + Fixed charge + Duty

