# Task 6: Electricity Bill Calculator
def calculate_bill(units):
    bill = 0
    if units > 300:
        bill += (units - 300) * 25
        units = 300
    if units > 200:
        bill += (units - 200) * 20
        units = 200
    if units > 100:
        bill += (units - 100) * 15
        units = 100
    bill += units * 10
    return bill


total_revenue = 0
customer = 0
while True:
    try:
        units = float(input("Enter units consumed (-1 to stop): "))
    except ValueError:
        print("Invalid input.")
        continue
    if units == -1:
        break
    if units < 0:
        print("Units cannot be negative.")
        continue
    customer += 1
    bill = calculate_bill(units)
    total_revenue += bill
    print(f"Customer {customer} bill: Rs. {bill}")

print(f"Total revenue collected: Rs. {total_revenue}")
