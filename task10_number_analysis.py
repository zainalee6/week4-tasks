# Task 10: Menu-Driven Number Analysis System
even = odd = 0
largest = None
total = count = 0

while True:
    try:
        num = int(input("Enter an integer (0 to stop): "))
    except ValueError:
        print("Invalid input. Enter an integer.")
        continue
    if num == 0:
        break
    if num < 0:
        continue
    count += 1
    total += num
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
    if largest is None or num > largest:
        largest = num

if count == 0:
    print("No positive numbers were entered.")
else:
    print(f"Even numbers: {even}")
    print(f"Odd numbers: {odd}")
    print(f"Largest: {largest}")
    print(f"Sum: {total}")
    print(f"Average: {total / count:.2f}")
