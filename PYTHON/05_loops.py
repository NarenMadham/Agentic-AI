"""
CONCEPT 5: LOOPS - FOR AND WHILE
=================================

Loops allow you to repeat code multiple times. This is essential for
processing collections of data, performing repetitive tasks, and
creating iterative algorithms.

KEY POINTS TO REMEMBER:
-----------------------
1. FOR loops iterate over sequences (lists, strings, ranges)
2. WHILE loops repeat as long as a condition is True
3. break statement exits the loop immediately
4. continue statement skips to the next iteration
5. else clause executes if loop completes normally (no break)
6. range() function generates sequences of numbers
7. enumerate() provides index and value in for loops
8. Infinite loops occur when while condition never becomes False
"""

# ============================================================================
# SECTION 1: FOR LOOPS - ITERATING OVER SEQUENCES
# ============================================================================
print("="*60)
print("FOR LOOPS - BASIC ITERATION")
print("="*60)

# Looping through a list
fruits = ["apple", "banana", "orange", "grape"]
print("Fruits in my basket:")
for fruit in fruits:
    print(f"  - {fruit}")

# Looping through a string (strings are sequences!)
word = "Python"
print(f"\nLetters in '{word}':")
for letter in word:
    print(f"  {letter}")

# ============================================================================
# SECTION 2: RANGE FUNCTION
# ============================================================================
print("\n" + "="*60)
print("RANGE FUNCTION")
print("="*60)

# range(stop) - from 0 to stop-1
print("range(5):")
for i in range(5):
    print(i, end=" ")
print()

# range(start, stop) - from start to stop-1
print("\nrange(2, 8):")
for i in range(2, 8):
    print(i, end=" ")
print()

# range(start, stop, step) - with custom increment
print("\nrange(0, 10, 2) - even numbers:")
for i in range(0, 10, 2):
    print(i, end=" ")
print()

# Negative step - counting backwards
print("\nrange(10, 0, -1) - countdown:")
for i in range(10, 0, -1):
    print(i, end=" ")
print("\nBlastoff!")

# ============================================================================
# SECTION 3: ENUMERATE - INDEX AND VALUE
# ============================================================================
print("\n" + "="*60)
print("ENUMERATE - GETTING INDEX AND VALUE")
print("="*60)

# enumerate() provides both index and value
students = ["Alice", "Bob", "Charlie", "Diana"]
print("Class roster:")
for index, student in enumerate(students):
    print(f"{index + 1}. {student}")

# Start enumerate from a different number
print("\nRoster starting from 10:")
for index, student in enumerate(students, start=10):
    print(f"{index}. {student}")

# ============================================================================
# SECTION 4: WHILE LOOPS
# ============================================================================
print("\n" + "="*60)
print("WHILE LOOPS")
print("="*60)

# Basic while loop
count = 1
print("Counting to 5:")
while count <= 5:
    print(f"  Count: {count}")
    count += 1

# While loop with user input simulation
attempts = 0
max_attempts = 3
password = "secret"
entered = ""

print("\nPassword entry simulation:")
while attempts < max_attempts and entered != password:
    attempts += 1
    # Simulating user input
    if attempts == 1:
        entered = "wrong"
    elif attempts == 2:
        entered = "incorrect"
    else:
        entered = "secret"
    
    print(f"Attempt {attempts}: {entered}")
    
    if entered == password:
        print("✓ Access granted!")
    elif attempts < max_attempts:
        print(f"✗ Wrong password. {max_attempts - attempts} attempts remaining")

if entered != password:
    print("✗ Account locked")

# ============================================================================
# SECTION 5: BREAK STATEMENT
# ============================================================================
print("\n" + "="*60)
print("BREAK STATEMENT")
print("="*60)

# Break exits the loop immediately
print("Searching for 'target' in list:")
items = ["apple", "banana", "target", "orange", "grape"]

for item in items:
    print(f"  Checking: {item}")
    if item == "target":
        print("  ✓ Found it! Stopping search.")
        break
else:
    print("  ✗ Target not found")

# Break in while loop
print("\nFinding first multiple of 7 after 50:")
number = 50
while True:  # Infinite loop!
    number += 1
    if number % 7 == 0:
        print(f"  Found: {number}")
        break

# ============================================================================
# SECTION 6: CONTINUE STATEMENT
# ============================================================================
print("\n" + "="*60)
print("CONTINUE STATEMENT")
print("="*60)

# Continue skips to next iteration
print("Print only even numbers from 1-10:")
for num in range(1, 11):
    if num % 2 != 0:  # If odd
        continue  # Skip the rest and go to next iteration
    print(f"  {num}")

# Skip negative numbers
print("\nProcessing numbers (skip negatives):")
numbers = [5, -2, 8, -7, 3, -1, 9]
for num in numbers:
    if num < 0:
        print(f"  Skipping {num}")
        continue
    print(f"  Processing {num} -> squared = {num**2}")

# ============================================================================
# SECTION 7: LOOP ELSE CLAUSE
# ============================================================================
print("\n" + "="*60)
print("LOOP ELSE CLAUSE")
print("="*60)

# else clause executes if loop completes normally (no break)
print("Searching for number 42:")
numbers = [10, 20, 30, 40, 50]

for num in numbers:
    if num == 42:
        print("  Found 42!")
        break
else:
    print("  42 not found in list")  # This executes

print("\nSearching for number 30:")
for num in numbers:
    if num == 30:
        print("  Found 30!")
        break
else:
    print("  30 not found in list")  # This doesn't execute

# ============================================================================
# SECTION 8: NESTED LOOPS
# ============================================================================
print("\n" + "="*60)
print("NESTED LOOPS")
print("="*60)

# Multiplication table
print("Multiplication table (3x3):")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j:2}", end="  |  ")
    print()

# Pattern printing
print("\nPattern:")
for row in range(1, 6):
    for col in range(row):
        print("*", end=" ")
    print()

# ============================================================================
# SECTION 9: LOOP CONTROL PATTERNS
# ============================================================================
print("\n" + "="*60)
print("COMMON LOOP PATTERNS")
print("="*60)

# Pattern 1: Accumulator pattern
print("Sum of numbers 1-10:")
total = 0
for num in range(1, 11):
    total += num
print(f"  Sum: {total}")

# Pattern 2: Counter pattern
print("\nCount even numbers in list:")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
count = 0
for num in numbers:
    if num % 2 == 0:
        count += 1
print(f"  Even numbers: {count}")

# Pattern 3: Find maximum
print("\nFind maximum value:")
values = [34, 67, 23, 89, 12, 56]
max_value = values[0]
for value in values:
    if value > max_value:
        max_value = value
print(f"  Maximum: {max_value}")

# Pattern 4: Build a new list
print("\nSquare all numbers:")
numbers = [1, 2, 3, 4, 5]
squared = []
for num in numbers:
    squared.append(num ** 2)
print(f"  Original: {numbers}")
print(f"  Squared: {squared}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Factorial calculation
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Factorial of {n}: {factorial}")

# Example 2: Fibonacci sequence
print(f"\nFirst 10 Fibonacci numbers:")
a, b = 0, 1
for _ in range(10):
    print(a, end=" ")
    a, b = b, a + b
print()

# Example 3: Prime number checker
number = 29
is_prime = True
if number < 2:
    is_prime = False
else:
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break

print(f"\n{number} is {'prime' if is_prime else 'not prime'}")

# Example 4: Grade average calculator
print("\nCalculating grade average:")
grades = [85, 92, 78, 90, 88]
total = 0
for grade in grades:
    total += grade
average = total / len(grades)
print(f"  Grades: {grades}")
print(f"  Average: {average:.1f}")

# Example 5: Reverse a string
text = "Python"
reversed_text = ""
for char in text:
    reversed_text = char + reversed_text
print(f"\nOriginal: {text}")
print(f"Reversed: {reversed_text}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. FOR loops iterate over sequences")
print("2. WHILE loops repeat while condition is True")
print("3. range() creates numeric sequences")
print("4. break exits loop, continue skips iteration")
print("5. enumerate() gives both index and value")
print("6. Nested loops multiply iteration counts")
print("7. Always ensure while loops will eventually end!")
print("="*60)
