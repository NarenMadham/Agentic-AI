"""
CONCEPT 14: LIST COMPREHENSIONS & GENERATORS
=============================================

List comprehensions provide a concise way to create lists. Generators
are memory-efficient iterators that generate values on-the-fly.

KEY POINTS TO REMEMBER:
-----------------------
1. List comprehensions are concise and readable
2. Syntax: [expression for item in iterable if condition]
3. Generators use () instead of [] or use 'yield'
4. Generators are memory-efficient (lazy evaluation)
5. Generator expressions look like list comprehensions
6. Use generators for large datasets
7. Can nest comprehensions but maintain readability
8. Dictionary and set comprehensions also exist
"""

# ============================================================================
# SECTION 1: BASIC LIST COMPREHENSIONS
# ============================================================================
print("="*60)
print("BASIC LIST COMPREHENSIONS")
print("="*60)

# Traditional approach
squares_traditional = []
for x in range(1, 6):
    squares_traditional.append(x**2)
print(f"Traditional: {squares_traditional}")

# List comprehension approach
squares = [x**2 for x in range(1, 6)]
print(f"Comprehension: {squares}")

# More examples
evens = [x for x in range(20) if x % 2 == 0]
print(f"Even numbers: {evens}")

# Transform strings
words = ["hello", "world", "python"]
uppercase = [word.upper() for word in words]
print(f"Uppercase: {uppercase}")

# Get lengths
lengths = [len(word) for word in words]
print(f"Word lengths: {lengths}")

# ============================================================================
# SECTION 2: LIST COMPREHENSIONS WITH CONDITIONS
# ============================================================================
print("\n" + "="*60)
print("LIST COMPREHENSIONS WITH CONDITIONS")
print("="*60)

# Filter with if
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [n for n in numbers if n % 2 == 0]
print(f"Even numbers: {evens}")

# Multiple conditions
divisible_by_3_or_5 = [n for n in range(1, 31) if n % 3 == 0 or n % 5 == 0]
print(f"Divisible by 3 or 5: {divisible_by_3_or_5}")

# if-else in comprehension
labels = ["Even" if n % 2 == 0 else "Odd" for n in range(1, 11)]
print(f"Labels: {labels}")

# Filter strings
words = ["apple", "banana", "avocado", "orange", "apricot"]
a_words = [word for word in words if word.startswith('a')]
print(f"Words starting with 'a': {a_words}")

# Complex condition
numbers = [1, -2, 3, -4, 5, -6, 7, -8, 9, -10]
positive_evens = [n for n in numbers if n > 0 and n % 2 == 0]
print(f"Positive even numbers: {positive_evens}")

# ============================================================================
# SECTION 3: NESTED LIST COMPREHENSIONS
# ============================================================================
print("\n" + "="*60)
print("NESTED LIST COMPREHENSIONS")
print("="*60)

# 2D list (matrix)
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print("Multiplication table:")
for row in matrix:
    print(f"  {row}")

# Flatten 2D list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
print(f"\nFlattened: {flattened}")

# Nested with condition
pairs = [(x, y) for x in range(1, 4) for y in range(1, 4) if x != y]
print(f"\nPairs where x != y: {pairs}")

# ============================================================================
# SECTION 4: DICTIONARY COMPREHENSIONS
# ============================================================================
print("\n" + "="*60)
print("DICTIONARY COMPREHENSIONS")
print("="*60)

# Basic dictionary comprehension
squares_dict = {x: x**2 for x in range(1, 6)}
print(f"Squares dict: {squares_dict}")

# From two lists
keys = ["name", "age", "city"]
values = ["Alice", 25, "NYC"]
person = {k: v for k, v in zip(keys, values)}
print(f"Person: {person}")

# Filter dictionary
scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "Diana": 95}
high_scores = {name: score for name, score in scores.items() if score >= 90}
print(f"High scores: {high_scores}")

# Transform values
prices = {"apple": 1.50, "banana": 0.75, "orange": 2.00}
discounted = {item: price * 0.9 for item, price in prices.items()}
print(f"Discounted prices: {discounted}")

# Invert dictionary
inverted = {v: k for k, v in squares_dict.items()}
print(f"Inverted: {inverted}")

# ============================================================================
# SECTION 5: SET COMPREHENSIONS
# ============================================================================
print("\n" + "="*60)
print("SET COMPREHENSIONS")
print("="*60)

# Basic set comprehension
squares_set = {x**2 for x in range(-5, 6)}
print(f"Squares (unique): {squares_set}")

# Remove duplicates with transformation
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique_squares = {n**2 for n in numbers}
print(f"Unique squares: {unique_squares}")

# String manipulation
words = ["Hello", "hello", "WORLD", "world"]
unique_lower = {word.lower() for word in words}
print(f"Unique lowercase: {unique_lower}")

# ============================================================================
# SECTION 6: GENERATOR EXPRESSIONS
# ============================================================================
print("\n" + "="*60)
print("GENERATOR EXPRESSIONS")
print("="*60)

# Generator expression (uses parentheses)
squares_gen = (x**2 for x in range(1, 6))
print(f"Generator object: {squares_gen}")
print(f"Generator values: {tuple(squares_gen)}")

# Memory comparison
import sys
list_comp = [x**2 for x in range(10000)]
gen_expr = (x**2 for x in range(10000))
print(f"\nList comprehension size: {sys.getsizeof(list_comp)} bytes")
print(f"Generator expression size: {sys.getsizeof(gen_expr)} bytes")

# Using generator with functions
numbers = (x for x in range(1, 101))
print(f"Sum of 1-100: {sum(numbers)}")

# ============================================================================
# SECTION 7: GENERATOR FUNCTIONS
# ============================================================================
print("\n" + "="*60)
print("GENERATOR FUNCTIONS")
print("="*60)

# Generator function with yield
def countdown(n):
    """Generator that counts down from n to 1"""
    while n > 0:
        yield n
        n -= 1

print("Countdown from 5:")
for num in countdown(5):
    print(f"  {num}")

# Fibonacci generator
def fibonacci(limit):
    """Generate Fibonacci numbers up to limit"""
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b

print("\nFibonacci numbers < 100:")
print(list(fibonacci(100)))

# Infinite generator
def infinite_sequence():
    """Generate infinite sequence of numbers"""
    num = 0
    while True:
        yield num
        num += 1

# Use with break to avoid infinite loop
print("\nFirst 10 from infinite sequence:")
gen = infinite_sequence()
for i in range(10):
    print(next(gen), end=" ")
print()

# ============================================================================
# SECTION 8: GENERATOR ADVANTAGES
# ============================================================================
print("\n" + "="*60)
print("GENERATOR ADVANTAGES")
print("="*60)

# Memory efficiency
def get_lines_list(filename):
    """Load entire file into memory"""
    with open(filename, 'r') as f:
        return f.readlines()

def get_lines_generator(filename):
    """Read file line by line (memory efficient)"""
    with open(filename, 'r') as f:
        for line in f:
            yield line.strip()

# Create test file
with open("test_gen.txt", "w") as f:
    for i in range(100):
        f.write(f"Line {i}\n")

# Generator approach
print("Processing large file with generator:")
count = 0
for line in get_lines_generator("test_gen.txt"):
    count += 1
print(f"Processed {count} lines efficiently")

# ============================================================================
# SECTION 9: ADVANCED COMPREHENSION PATTERNS
# ============================================================================
print("\n" + "="*60)
print("ADVANCED COMPREHENSION PATTERNS")
print("="*60)

# Multiple if conditions
numbers = range(1, 101)
special = [n for n in numbers if n % 3 == 0 if n % 5 == 0]
print(f"Divisible by both 3 and 5: {special}")

# Nested comprehension with condition
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
evens_only = [[num for num in row if num % 2 == 0] for row in matrix]
print(f"Even numbers only: {evens_only}")

# Comprehension with function call
def process(x):
    return x**2 + 2*x + 1

results = [process(x) for x in range(5)]
print(f"Function results: {results}")

# Tuple unpacking in comprehension
points = [(1, 2), (3, 4), (5, 6)]
distances = [x**2 + y**2 for x, y in points]
print(f"Distances: {distances}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Parse CSV data
csv_data = "name,age,city\nAlice,25,NYC\nBob,30,LA\nCharlie,35,Chicago"
lines = csv_data.split('\n')
header = lines[0].split(',')
data = [dict(zip(header, line.split(','))) for line in lines[1:]]
print("Parsed CSV:")
for person in data:
    print(f"  {person}")

# Example 2: Filter and transform
prices = [("apple", 1.50), ("banana", 0.75), ("orange", 2.00), ("grape", 3.00)]
expensive = {item: price for item, price in prices if price > 1.00}
print(f"\nExpensive items: {expensive}")

# Example 3: Data cleaning
messy_data = ["  hello  ", "WORLD  ", "  Python", "  "]
cleaned = [s.strip().title() for s in messy_data if s.strip()]
print(f"\nCleaned data: {cleaned}")

# Example 4: Prime number generator
def primes_up_to(n):
    """Generate prime numbers up to n"""
    for num in range(2, n + 1):
        if all(num % i != 0 for i in range(2, int(num**0.5) + 1)):
            yield num

print(f"\nPrimes up to 50: {list(primes_up_to(50))}")

# Example 5: File size calculator
from pathlib import Path

def get_file_sizes(directory="."):
    """Generator that yields file sizes"""
    for file in Path(directory).iterdir():
        if file.is_file() and file.suffix == ".txt":
            yield (file.name, file.stat().st_size)

print("\nText file sizes:")
for name, size in get_file_sizes():
    print(f"  {name}: {size} bytes")

# Example 6: Batch processor
def batch_process(items, batch_size=3):
    """Process items in batches"""
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch

numbers = list(range(1, 11))
print("\nBatched processing:")
for batch in batch_process(numbers):
    print(f"  Processing batch: {batch}")

# Clean up test file
import os
if os.path.exists("test_gen.txt"):
    os.remove("test_gen.txt")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. List comprehensions: [expr for item in iterable if condition]")
print("2. Generators use () or yield keyword")
print("3. Generators are memory-efficient (lazy evaluation)")
print("4. Dict/set comprehensions follow same pattern")
print("5. Use generators for large datasets or infinite sequences")
print("6. next() gets next value from generator")
print("7. Generators can only be iterated once")
print("8. Comprehensions are more readable than loops")
print("="*60)
