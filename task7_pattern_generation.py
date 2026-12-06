# Task 7: Pattern Generation
n = int(input("Enter a positive integer: "))
if n < 1:
    print("Please enter a positive integer.")
else:
    print("\nPattern:")
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end="")
        print()

    print("\nInverted pattern:")
    for i in range(n, 0, -1):
        for j in range(1, i + 1):
            print(j, end="")
        print()

    print(f"\nMultiplication table (1 to {n}):")
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print(f"{i * j:4}", end="")
        print()
