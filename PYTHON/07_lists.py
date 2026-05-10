"""
CONCEPT 7: LISTS
================

Lists are ordered, mutable collections that can hold items of any type.
They are one of the most versatile and commonly used data structures
in Python.

KEY POINTS TO REMEMBER:
-----------------------
1. Lists are MUTABLE - they can be changed after creation
2. Lists are ORDERED - items maintain their position
3. Lists allow DUPLICATES - same value can appear multiple times
4. Lists are indexed starting from 0
5. Negative indices count from the end (-1 is last item)
6. Lists can contain mixed data types
7. Lists can be nested (lists within lists)
8. Many built-in methods for list manipulation
"""

# ============================================================================
# SECTION 1: CREATING LISTS
# ============================================================================
print("="*60)
print("CREATING LISTS")
print("="*60)

# Empty list
empty_list = []
also_empty = list()

# List with values
numbers = [1, 2, 3, 4, 5]
fruits = ["apple", "banana", "orange"]
mixed = [1, "hello", 3.14, True, None]

print(f"Numbers: {numbers}")
print(f"Fruits: {fruits}")
print(f"Mixed types: {mixed}")

# List from range
from_range = list(range(1, 6))
print(f"From range: {from_range}")

# List from string
letters = list("Python")
print(f"Letters: {letters}")

# ============================================================================
# SECTION 2: ACCESSING ELEMENTS
# ============================================================================
print("\n" + "="*60)
print("ACCESSING ELEMENTS")
print("="*60)

fruits = ["apple", "banana", "orange", "grape", "mango"]

# Positive indexing (0-based)
print(f"First fruit: {fruits[0]}")
print(f"Second fruit: {fruits[1]}")
print(f"Third fruit: {fruits[2]}")

# Negative indexing (from end)
print(f"Last fruit: {fruits[-1]}")
print(f"Second to last: {fruits[-2]}")

# Getting index of element
index = fruits.index("orange")
print(f"'orange' is at index: {index}")

# ============================================================================
# SECTION 3: SLICING
# ============================================================================
print("\n" + "="*60)
print("SLICING")
print("="*60)

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Basic slicing [start:stop]
print(f"numbers[2:5]: {numbers[2:5]}")      # Items 2, 3, 4
print(f"numbers[:4]: {numbers[:4]}")        # First 4 items
print(f"numbers[6:]: {numbers[6:]}")        # From index 6 to end
print(f"numbers[:]: {numbers[:]}")          # All items (copy)

# Slicing with step [start:stop:step]
print(f"numbers[::2]: {numbers[::2]}")      # Every 2nd item
print(f"numbers[1::2]: {numbers[1::2]}")    # Odd indices
print(f"numbers[::-1]: {numbers[::-1]}")    # Reversed!

# ============================================================================
# SECTION 4: MODIFYING LISTS
# ============================================================================
print("\n" + "="*60)
print("MODIFYING LISTS")
print("="*60)

fruits = ["apple", "banana", "orange"]
print(f"Original: {fruits}")

# Change single element
fruits[1] = "blueberry"
print(f"After change: {fruits}")

# Change multiple elements with slicing
fruits[0:2] = ["kiwi", "mango"]
print(f"After slice change: {fruits}")

# ============================================================================
# SECTION 5: ADDING ELEMENTS
# ============================================================================
print("\n" + "="*60)
print("ADDING ELEMENTS")
print("="*60)

fruits = ["apple", "banana"]
print(f"Start: {fruits}")

# append() - add single item to end
fruits.append("orange")
print(f"After append: {fruits}")

# insert() - add item at specific position
fruits.insert(1, "blueberry")
print(f"After insert at 1: {fruits}")

# extend() - add multiple items
fruits.extend(["grape", "mango"])
print(f"After extend: {fruits}")

# + operator - concatenate lists
more_fruits = fruits + ["kiwi", "pear"]
print(f"After concatenation: {more_fruits}")

# ============================================================================
# SECTION 6: REMOVING ELEMENTS
# ============================================================================
print("\n" + "="*60)
print("REMOVING ELEMENTS")
print("="*60)

fruits = ["apple", "banana", "orange", "grape", "mango"]
print(f"Start: {fruits}")

# remove() - remove first occurrence of value
fruits.remove("orange")
print(f"After remove('orange'): {fruits}")

# pop() - remove and return last item
last = fruits.pop()
print(f"Popped: {last}")
print(f"After pop(): {fruits}")

# pop(index) - remove and return item at index
second = fruits.pop(1)
print(f"Popped at 1: {second}")
print(f"After pop(1): {fruits}")

# del - delete by index or slice
fruits = ["apple", "banana", "orange", "grape", "mango"]
del fruits[2]
print(f"After del fruits[2]: {fruits}")

# clear() - remove all items
fruits_copy = fruits.copy()
fruits_copy.clear()
print(f"After clear(): {fruits_copy}")

# ============================================================================
# SECTION 7: LIST METHODS
# ============================================================================
print("\n" + "="*60)
print("LIST METHODS")
print("="*60)

numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
print(f"Original: {numbers}")

# sort() - sort in place
numbers_copy = numbers.copy()
numbers_copy.sort()
print(f"After sort(): {numbers_copy}")

# sorted() - return new sorted list
sorted_nums = sorted(numbers)
print(f"sorted(): {sorted_nums}")
print(f"Original unchanged: {numbers}")

# reverse() - reverse in place
numbers_copy = numbers.copy()
numbers_copy.reverse()
print(f"After reverse(): {numbers_copy}")

# count() - count occurrences
count = numbers.count(5)
print(f"Count of 5: {count}")

# ============================================================================
# SECTION 8: LIST OPERATIONS
# ============================================================================
print("\n" + "="*60)
print("LIST OPERATIONS")
print("="*60)

list1 = [1, 2, 3]
list2 = [4, 5, 6]

# Concatenation
combined = list1 + list2
print(f"{list1} + {list2} = {combined}")

# Repetition
repeated = list1 * 3
print(f"{list1} * 3 = {repeated}")

# Membership
print(f"2 in {list1}: {2 in list1}")
print(f"10 in {list1}: {10 in list1}")

# Length
print(f"len({combined}): {len(combined)}")

# Min, max, sum (for numeric lists)
numbers = [5, 2, 9, 1, 7]
print(f"\nNumbers: {numbers}")
print(f"min(): {min(numbers)}")
print(f"max(): {max(numbers)}")
print(f"sum(): {sum(numbers)}")

# ============================================================================
# SECTION 9: NESTED LISTS (2D LISTS)
# ============================================================================
print("\n" + "="*60)
print("NESTED LISTS")
print("="*60)

# 2D list (matrix)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrix:")
for row in matrix:
    print(row)

# Accessing elements
print(f"\nElement at row 1, col 2: {matrix[1][2]}")  # 6
print(f"First row: {matrix[0]}")
print(f"Last element: {matrix[-1][-1]}")  # 9

# ============================================================================
# SECTION 10: LIST COMPREHENSIONS
# ============================================================================
print("\n" + "="*60)
print("LIST COMPREHENSIONS")
print("="*60)

# Basic comprehension
squares = [x**2 for x in range(1, 6)]
print(f"Squares: {squares}")

# With condition
evens = [x for x in range(1, 11) if x % 2 == 0]
print(f"Evens: {evens}")

# Transform strings
fruits = ["apple", "banana", "orange"]
uppercase = [fruit.upper() for fruit in fruits]
print(f"Uppercase: {uppercase}")

# Nested comprehension
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print(f"Multiplication table: {matrix}")

# ============================================================================
# SECTION 11: COPYING LISTS
# ============================================================================
print("\n" + "="*60)
print("COPYING LISTS")
print("="*60)

original = [1, 2, 3, 4, 5]

# Reference (NOT a copy!)
ref = original
ref.append(6)
print(f"Original after ref.append(6): {original}")  # Also changed!

# Shallow copy methods
original = [1, 2, 3, 4, 5]
copy1 = original.copy()
copy2 = original[:]
copy3 = list(original)

copy1.append(6)
print(f"Original: {original}")
print(f"Copy1 (after append): {copy1}")

# ============================================================================
# SECTION 12: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Shopping cart
cart = []
cart.append(("Apple", 1.50, 3))
cart.append(("Banana", 0.75, 6))
cart.append(("Orange", 2.00, 2))

print("Shopping Cart:")
total = 0
for item, price, qty in cart:
    subtotal = price * qty
    total += subtotal
    print(f"  {item}: ${price} x {qty} = ${subtotal:.2f}")
print(f"Total: ${total:.2f}")

# Example 2: Remove duplicates while preserving order
numbers = [1, 3, 2, 3, 4, 2, 5, 1, 6]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
print(f"\nOriginal: {numbers}")
print(f"Unique: {unique}")

# Example 3: Find all indices of a value
numbers = [1, 2, 3, 2, 4, 2, 5]
indices = [i for i, x in enumerate(numbers) if x == 2]
print(f"\nList: {numbers}")
print(f"Indices of 2: {indices}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Lists are mutable and ordered")
print("2. Use [index] to access, slicing for subsets")
print("3. Many methods: append, extend, insert, remove, pop")
print("4. List comprehensions for concise transformations")
print("5. Be careful with copying (use .copy() or [:])")
print("6. Negative indices count from end")
print("="*60)
