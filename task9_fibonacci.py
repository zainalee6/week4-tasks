# Task 9: Fibonacci Sequence and Sum
n = int(input("How many terms to generate? "))
while n < 1:
    print("Number of terms must be at least 1.")
    n = int(input("How many terms to generate? "))

a, b = 0, 1
total = even = odd = 0
terms = []
for _ in range(n):
    terms.append(a)
    total += a
    if a % 2 == 0:
        even += 1
    else:
        odd += 1
    a, b = b, a + b

print(*terms)
print("Sum:", total)
print("Even terms:", even)
print("Odd terms:", odd)
