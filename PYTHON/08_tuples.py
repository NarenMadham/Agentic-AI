"""
CONCEPT 8: TUPLES
=================

Tuples are ordered, IMMUTABLE collections. Once created, they cannot
be changed. They're similar to lists but with one crucial difference:
immutability.

KEY POINTS TO REMEMBER:
-----------------------
1. Tuples are IMMUTABLE - cannot be changed after creation
2. Tuples are ORDERED - items maintain their position
3. Tuples allow DUPLICATES
4. Tuples are faster than lists
5. Tuples can be used as dictionary keys (lists cannot)
6. Parentheses () are used (but sometimes optional)
7. Single element tuple needs trailing comma: (1,)
8. Tuple unpacking is very useful
"""

# ============================================================================
# SECTION 1: CREATING TUPLES
# ============================================================================
print("="*60)
print("CREATING TUPLES")
print("="*60)

# Empty tuple
empty = ()
also_empty = tuple()

# Tuple with values
numbers = (1, 2, 3, 4, 5)
fruits = ("apple", "banana", "orange")
mixed = (1, "hello", 3.14, True, None)

print(f"Numbers: {numbers}")
print(f"Fruits: {fruits}")
print(f"Mixed: {mixed}")

# Without parentheses (still a tuple!)
coordinates = 10, 20, 30
print(f"Coordinates: {coordinates}, type: {type(coordinates)}")

# Single element tuple (comma required!)
single_wrong = (1)      # This is just an int!
single_right = (1,)     # This is a tuple
also_single = 1,

print(f"single_wrong: {single_wrong}, type: {type(single_wrong)}")
print(f"single_right: {single_right}, type: {type(single_right)}")

# Tuple from iterable
from_list = tuple([1, 2, 3, 4, 5])
from_string = tuple("Python")
from_range = tuple(range(5))

print(f"From list: {from_list}")
print(f"From string: {from_string}")
print(f"From range: {from_range}")

# ============================================================================
# SECTION 2: ACCESSING ELEMENTS
# ============================================================================
print("\n" + "="*60)
print("ACCESSING ELEMENTS")
print("="*60)

fruits = ("apple", "banana", "orange", "grape", "mango")

# Indexing (same as lists)
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")
print(f"Second to last: {fruits[-2]}")

# Slicing
print(f"First 3: {fruits[:3]}")
print(f"Last 2: {fruits[-2:]}")
print(f"Middle: {fruits[1:4]}")

# ============================================================================
# SECTION 3: IMMUTABILITY
# ============================================================================
print("\n" + "="*60)
print("IMMUTABILITY")
print("="*60)

numbers = (1, 2, 3, 4, 5)
print(f"Original: {numbers}")

# These would cause errors:
# numbers[0] = 10           # TypeError
# numbers.append(6)         # AttributeError
# numbers.remove(3)         # AttributeError

# But you can create a new tuple
new_numbers = numbers + (6, 7, 8)
print(f"New tuple (concatenated): {new_numbers}")

# You can reassign the variable
numbers = (10, 20, 30)
print(f"Reassigned: {numbers}")

# Mutable objects inside tuples CAN be modified!
mixed_tuple = ([1, 2, 3], "hello", 42)
print(f"\nBefore: {mixed_tuple}")
mixed_tuple[0].append(4)  # Modifying the list inside
print(f"After: {mixed_tuple}")

# ============================================================================
# SECTION 4: TUPLE METHODS
# ============================================================================
print("\n" + "="*60)
print("TUPLE METHODS")
print("="*60)

numbers = (1, 2, 3, 2, 4, 2, 5, 2)

# count() - count occurrences
count_2 = numbers.count(2)
print(f"Tuple: {numbers}")
print(f"Count of 2: {count_2}")

# index() - find first occurrence
index_3 = numbers.index(3)
print(f"Index of 3: {index_3}")

# That's it! Only 2 methods because tuples are immutable

# ============================================================================
# SECTION 5: TUPLE OPERATIONS
# ============================================================================
print("\n" + "="*60)
print("TUPLE OPERATIONS")
print("="*60)

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

# Concatenation
combined = tuple1 + tuple2
print(f"{tuple1} + {tuple2} = {combined}")

# Repetition
repeated = tuple1 * 3
print(f"{tuple1} * 3 = {repeated}")

# Membership
print(f"2 in {tuple1}: {2 in tuple1}")
print(f"10 in {tuple1}: {10 in tuple1}")

# Length
print(f"len({combined}): {len(combined)}")

# Min, max, sum (for numeric tuples)
numbers = (5, 2, 9, 1, 7)
print(f"\nNumbers: {numbers}")
print(f"min: {min(numbers)}")
print(f"max: {max(numbers)}")
print(f"sum: {sum(numbers)}")

# ============================================================================
# SECTION 6: TUPLE UNPACKING
# ============================================================================
print("\n" + "="*60)
print("TUPLE UNPACKING")
print("="*60)

# Basic unpacking
point = (10, 20)
x, y = point
print(f"Point: {point}")
print(f"x = {x}, y = {y}")

# Multiple assignment
name, age, city = ("Alice", 25, "NYC")
print(f"Name: {name}, Age: {age}, City: {city}")

# Swapping variables
a = 5
b = 10
print(f"Before swap: a={a}, b={b}")
a, b = b, a
print(f"After swap: a={a}, b={b}")

# Unpacking with * (extended unpacking)
numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9)
first, second, *rest, last = numbers
print(f"\nNumbers: {numbers}")
print(f"first: {first}")
print(f"second: {second}")
print(f"rest: {rest}")  # This is a list!
print(f"last: {last}")

# Ignore values with _
_, _, third, *_ = numbers
print(f"Third element: {third}")

# ============================================================================
# SECTION 7: TUPLES VS LISTS
# ============================================================================
print("\n" + "="*60)
print("TUPLES VS LISTS")
print("="*60)

# Size comparison
import sys

list_example = [1, 2, 3, 4, 5]
tuple_example = (1, 2, 3, 4, 5)

print(f"List size: {sys.getsizeof(list_example)} bytes")
print(f"Tuple size: {sys.getsizeof(tuple_example)} bytes")
print("Tuples use less memory!")

# When to use tuples:
print("\nUse TUPLES when:")
print("  - Data should not change")
print("  - Need dictionary keys")
print("  - Want slightly better performance")
print("  - Representing fixed structure (coordinates, RGB colors)")

print("\nUse LISTS when:")
print("  - Data will change")
print("  - Need to add/remove items")
print("  - Order matters and will change")

# ============================================================================
# SECTION 8: NESTED TUPLES
# ============================================================================
print("\n" + "="*60)
print("NESTED TUPLES")
print("="*60)

# Tuple of tuples
matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

print("Matrix:")
for row in matrix:
    print(row)

print(f"\nElement [1][2]: {matrix[1][2]}")

# Database-like records
employees = (
    ("Alice", "Engineering", 75000),
    ("Bob", "Sales", 65000),
    ("Charlie", "Engineering", 80000),
    ("Diana", "Marketing", 70000)
)

print("\nEmployees:")
for name, dept, salary in employees:
    print(f"  {name}: {dept} - ${salary:,}")

# ============================================================================
# SECTION 9: NAMED TUPLES
# ============================================================================
print("\n" + "="*60)
print("NAMED TUPLES")
print("="*60)

from collections import namedtuple

# Define a named tuple
Point = namedtuple('Point', ['x', 'y'])
Person = namedtuple('Person', ['name', 'age', 'city'])

# Create instances
p1 = Point(10, 20)
p2 = Point(x=30, y=40)

print(f"Point 1: {p1}")
print(f"  x: {p1.x}, y: {p1.y}")
print(f"  Access by index: [{p1[0]}, {p1[1]}]")

person = Person("Alice", 25, "NYC")
print(f"\nPerson: {person}")
print(f"  Name: {person.name}")
print(f"  Age: {person.age}")
print(f"  City: {person.city}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Return multiple values from function
def get_stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

data = [23, 45, 67, 34, 89, 56]
min_val, max_val, avg_val = get_stats(data)
print(f"Data: {data}")
print(f"Min: {min_val}, Max: {max_val}, Avg: {avg_val:.2f}")

# Example 2: Dictionary with tuple keys
locations = {
    (40.7128, -74.0060): "New York",
    (51.5074, -0.1278): "London",
    (35.6762, 139.6503): "Tokyo"
}

print("\nLocations:")
for coords, city in locations.items():
    lat, lon = coords
    print(f"  {city}: {lat}°, {lon}°")

# Example 3: RGB colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

def mix_colors(color1, color2):
    r = (color1[0] + color2[0]) // 2
    g = (color1[1] + color2[1]) // 2
    b = (color1[2] + color2[2]) // 2
    return (r, g, b)

yellow = mix_colors(RED, GREEN)
print(f"\nRED + GREEN = {yellow} (Yellow)")

# Example 4: Coordinate system
def distance(point1, point2):
    x1, y1 = point1
    x2, y2 = point2
    return ((x2 - x1)**2 + (y2 - y1)**2)**0.5

p1 = (0, 0)
p2 = (3, 4)
dist = distance(p1, p2)
print(f"\nDistance from {p1} to {p2}: {dist}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Tuples are immutable - cannot be changed")
print("2. Use () for creation, comma makes it a tuple")
print("3. Faster and more memory efficient than lists")
print("4. Great for fixed data, coordinates, return values")
print("5. Tuple unpacking is powerful and concise")
print("6. Can be used as dictionary keys")
print("7. Use namedtuple for self-documenting code")
print("="*60)
