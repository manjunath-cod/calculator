import random

# Generate two random integers between 1 and 100
a = random.randint(1, 100)
b = random.randint(1, 100)

print(f"Random numbers: a = {a}, b = {b}")

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

# Handle division safely
if b != 0:
    print("Division:", a / b)
else:
    print("Division: Error! Division by zero.")
