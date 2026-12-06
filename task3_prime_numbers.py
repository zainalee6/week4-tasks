# Task 3: Prime Number Analysis
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

primes = []
for num in range(start, end + 1):
    if num < 2:
        continue
    is_prime = True
    for d in range(2, int(num ** 0.5) + 1):
        if num % d == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(num)

print("Prime numbers:", *primes)
print("Count:", len(primes))
print("Sum:", sum(primes))
