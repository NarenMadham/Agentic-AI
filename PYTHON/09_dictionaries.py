"""
CONCEPT 9: DICTIONARIES
========================

Dictionaries are unordered collections of key-value pairs. They provide
fast lookup by key and are one of the most powerful data structures in Python.

KEY POINTS TO REMEMBER:
-----------------------
1. Dictionaries store KEY-VALUE pairs
2. Keys must be UNIQUE and IMMUTABLE (strings, numbers, tuples)
3. Values can be ANY type and can duplicate
4. Dictionaries are MUTABLE - can be changed after creation
5. Fast lookups - O(1) average time complexity
6. Use {} or dict() to create
7. Keys are unordered (Python 3.7+ maintains insertion order)
8. Many useful methods for manipulation
"""

# ============================================================================
# SECTION 1: CREATING DICTIONARIES
# ============================================================================
print("="*60)
print("CREATING DICTIONARIES")
print("="*60)

# Empty dictionary
empty = {}
also_empty = dict()

# Dictionary with values
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}
print(f"Person: {person}")

# Different value types
mixed = {
    "string": "hello",
    "number": 42,
    "float": 3.14,
    "list": [1, 2, 3],
    "tuple": (4, 5, 6),
    "dict": {"nested": "value"}
}
print(f"Mixed types: {mixed}")

# Using dict() constructor
from_pairs = dict([("a", 1), ("b", 2), ("c", 3)])
with_keywords = dict(name="Bob", age=30, city="London")
print(f"From pairs: {from_pairs}")
print(f"With keywords: {with_keywords}")

# ============================================================================
# SECTION 2: ACCESSING VALUES
# ============================================================================
print("\n" + "="*60)
print("ACCESSING VALUES")
print("="*60)

person = {"name": "Alice", "age": 25, "city": "New York"}

# Using square brackets
name = person["name"]
age = person["age"]
print(f"Name: {name}, Age: {age}")

# Using get() method (safer - no error if key missing)
city = person.get("city")
country = person.get("country")  # Returns None
country_default = person.get("country", "USA")  # Returns default

print(f"City: {city}")
print(f"Country: {country}")
print(f"Country with default: {country_default}")

# KeyError example
# print(person["country"])  # Would raise KeyError!

# ============================================================================
# SECTION 3: ADDING AND MODIFYING
# ============================================================================
print("\n" + "="*60)
print("ADDING AND MODIFYING")
print("="*60)

person = {"name": "Alice", "age": 25}
print(f"Original: {person}")

# Add new key-value pair
person["city"] = "New York"
print(f"After adding city: {person}")

# Modify existing value
person["age"] = 26
print(f"After modifying age: {person}")

# Add multiple items with update()
person.update({"job": "Engineer", "salary": 75000})
print(f"After update: {person}")

# Merge dictionaries (Python 3.9+)
extra = {"hobby": "Reading", "pet": "Cat"}
person = person | extra
print(f"After merge: {person}")

# ============================================================================
# SECTION 4: REMOVING ITEMS
# ============================================================================
print("\n" + "="*60)
print("REMOVING ITEMS")
print("="*60)

person = {
    "name": "Alice",
    "age": 26,
    "city": "New York",
    "job": "Engineer"
}
print(f"Original: {person}")

# pop() - remove and return value
age = person.pop("age")
print(f"Popped age: {age}")
print(f"After pop: {person}")

# pop() with default
salary = person.pop("salary", "Not found")
print(f"Pop missing key: {salary}")

# popitem() - remove and return last item (Python 3.7+)
item = person.popitem()
print(f"Popped item: {item}")
print(f"After popitem: {person}")

# del - delete by key
del person["city"]
print(f"After del: {person}")

# clear() - remove all items
person_copy = person.copy()
person_copy.clear()
print(f"After clear: {person_copy}")

# ============================================================================
# SECTION 5: DICTIONARY METHODS
# ============================================================================
print("\n" + "="*60)
print("DICTIONARY METHODS")
print("="*60)

person = {"name": "Alice", "age": 25, "city": "New York"}

# keys() - get all keys
keys = person.keys()
print(f"Keys: {list(keys)}")

# values() - get all values
values = person.values()
print(f"Values: {list(values)}")

# items() - get all key-value pairs
items = person.items()
print(f"Items: {list(items)}")

# Iterate over dictionary
print("\nIterating over items:")
for key, value in person.items():
    print(f"  {key}: {value}")

# Check if key exists
print(f"\n'name' in dict: {'name' in person}")
print(f"'job' in dict: {'job' in person}")

# ============================================================================
# SECTION 6: DICTIONARY COMPREHENSIONS
# ============================================================================
print("\n" + "="*60)
print("DICTIONARY COMPREHENSIONS")
print("="*60)

# Create dict from list
numbers = [1, 2, 3, 4, 5]
squares = {x: x**2 for x in numbers}
print(f"Squares: {squares}")

# With condition
even_squares = {x: x**2 for x in numbers if x % 2 == 0}
print(f"Even squares: {even_squares}")

# Transform existing dict
prices = {"apple": 1.50, "banana": 0.75, "orange": 2.00}
discounted = {item: price * 0.9 for item, price in prices.items()}
print(f"Original prices: {prices}")
print(f"Discounted: {discounted}")

# Swap keys and values
original = {"a": 1, "b": 2, "c": 3}
swapped = {value: key for key, value in original.items()}
print(f"Original: {original}")
print(f"Swapped: {swapped}")

# ============================================================================
# SECTION 7: NESTED DICTIONARIES
# ============================================================================
print("\n" + "="*60)
print("NESTED DICTIONARIES")
print("="*60)

# Dictionary of dictionaries
employees = {
    "E001": {
        "name": "Alice",
        "department": "Engineering",
        "salary": 75000
    },
    "E002": {
        "name": "Bob",
        "department": "Sales",
        "salary": 65000
    },
    "E003": {
        "name": "Charlie",
        "department": "Engineering",
        "salary": 80000
    }
}

print("Employees:")
for emp_id, info in employees.items():
    print(f"  {emp_id}: {info['name']} - {info['department']}")

# Accessing nested values
alice_salary = employees["E001"]["salary"]
print(f"\nAlice's salary: ${alice_salary:,}")

# ============================================================================
# SECTION 8: DEFAULT DICTIONARIES
# ============================================================================
print("\n" + "="*60)
print("DEFAULTDICT")
print("="*60)

from collections import defaultdict

# Regular dict - need to check if key exists
word_count = {}
words = ["apple", "banana", "apple", "orange", "banana", "apple"]

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(f"Word count (regular dict): {word_count}")

# defaultdict - automatically creates default value
word_count2 = defaultdict(int)  # int() returns 0
for word in words:
    word_count2[word] += 1  # No need to check!

print(f"Word count (defaultdict): {dict(word_count2)}")

# defaultdict with list
groups = defaultdict(list)
students = [("Alice", "A"), ("Bob", "B"), ("Charlie", "A"), ("Diana", "B")]

for name, grade in students:
    groups[grade].append(name)

print(f"Grouped by grade: {dict(groups)}")

# ============================================================================
# SECTION 9: COUNTER
# ============================================================================
print("\n" + "="*60)
print("COUNTER")
print("="*60)

from collections import Counter

# Count elements in a list
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
counter = Counter(numbers)
print(f"Counter: {counter}")

# Count characters in string
text = "hello world"
char_count = Counter(text)
print(f"Character count: {char_count}")

# Most common elements
print(f"Most common 2: {counter.most_common(2)}")

# Arithmetic with counters
c1 = Counter(['a', 'b', 'c', 'a'])
c2 = Counter(['a', 'b', 'd'])
print(f"c1: {c1}")
print(f"c2: {c2}")
print(f"c1 + c2: {c1 + c2}")
print(f"c1 - c2: {c1 - c2}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Phone book
phonebook = {
    "Alice": "555-1234",
    "Bob": "555-2345",
    "Charlie": "555-3456"
}

def lookup(name):
    return phonebook.get(name, "Not found")

print(f"Alice's number: {lookup('Alice')}")
print(f"Diana's number: {lookup('Diana')}")

# Example 2: Inventory system
inventory = {
    "laptop": {"price": 999.99, "stock": 5},
    "mouse": {"price": 29.99, "stock": 20},
    "keyboard": {"price": 79.99, "stock": 15}
}

print("\nInventory:")
for item, details in inventory.items():
    total_value = details["price"] * details["stock"]
    print(f"  {item.title()}: ${details['price']:.2f} x {details['stock']} = ${total_value:.2f}")

# Example 3: Grade book
grades = {
    "Alice": [85, 90, 92],
    "Bob": [78, 82, 88],
    "Charlie": [92, 95, 98]
}

print("\nGrade Report:")
for student, scores in grades.items():
    average = sum(scores) / len(scores)
    print(f"  {student}: {scores} -> Average: {average:.1f}")

# Example 4: Word frequency
text = "the quick brown fox jumps over the lazy dog the fox"
words = text.split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print(f"\nWord frequency in '{text}':")
for word, count in sorted(frequency.items(), key=lambda x: x[1], reverse=True):
    print(f"  '{word}': {count}")

# Example 5: Configuration settings
config = {
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "mydb"
    },
    "cache": {
        "enabled": True,
        "ttl": 3600
    },
    "debug": False
}

print(f"\nDatabase config: {config['database']}")
print(f"Cache enabled: {config['cache']['enabled']}")
print(f"Debug mode: {config['debug']}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Dictionaries store key-value pairs")
print("2. Keys must be unique and immutable")
print("3. Use get() to avoid KeyError")
print("4. Dict comprehensions for concise creation")
print("5. defaultdict for automatic default values")
print("6. Counter for counting elements")
print("7. Fast lookups make dicts very efficient")
print("="*60)
