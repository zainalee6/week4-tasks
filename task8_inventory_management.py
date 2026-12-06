# Task 8: Inventory Management System
stock = 100
total_sold = 0

while stock > 0:
    try:
        qty = int(input(f"Stock: {stock}. Enter quantity sold (-1 to stop): "))
    except ValueError:
        print("Invalid input. Enter a whole number.")
        continue
    if qty == -1:
        break
    if qty <= 0:
        print("Error: quantity must be greater than zero.")
        continue
    if qty > stock:
        print("Error: not enough stock. Transaction rejected.")
        continue
    stock -= qty
    total_sold += qty
    print(f"Sale recorded. Remaining stock: {stock}")

if stock == 0:
    print("Stock is empty.")
print(f"Total units sold: {total_sold}")
print(f"Remaining stock: {stock}")
