"""
PRACTICE CHALLENGE: DICTIONARIES
=================================

TASK: Master Dictionary Operations

Practice working with dictionaries through various scenarios.

REQUIREMENTS:
-------------

Part 1: Basic Dictionary Operations
- Create student dict: name, age, grade, subjects (list)
- Add new key-value pair: email
- Modify existing value: update grade
- Remove a key using pop()
- Print all keys
- Print all values
- Print all items
- Check if key exists

Part 2: Phone Book Application
Create phone book dictionary:
- Add 5 contacts (name: number)
- Search for contact by name
- Update a phone number
- Delete a contact
- List all contacts alphabetically
- Count total contacts

Part 3: Inventory Management
Create inventory dict:
Key: product_name
Value: {"price": float, "stock": int, "category": str}
- Add 6 products from 3 categories
- Calculate total inventory value
- Find most expensive product
- List products by category
- Update stock for a product
- Remove out-of-stock items (stock = 0)

Part 4: Grade Book System
Create grade book:
Key: student_name
Value: {"Math": grade, "Science": grade, "English": grade}
- 5 students, 3 subjects each
- Calculate average grade per student
- Calculate average grade per subject
- Find student with highest average
- Find subject with lowest average
- List students who passed all subjects (>= 60)

Part 5: Word Frequency Counter
Given text: "the quick brown fox jumps over the lazy dog and the fox runs away"
- Count frequency of each word
- Find most common word
- Find words that appear only once
- Create dict of words by length
- Remove words shorter than 3 characters

Part 6: Dictionary Comprehensions
Create dict comprehensions for:
- Numbers 1-10 mapped to their cubes
- Even numbers from 1-20 mapped to their squares
- Characters in "Python" mapped to their ASCII values
- Words in list mapped to their lengths
- Temperature conversion dict (Celsius to Fahrenheit for 0-100)

Part 7: Nested Dictionaries
Create company structure:
{
    "Engineering": {
        "Alice": {"role": "Senior", "salary": 120000},
        "Bob": {"role": "Junior", "salary": 70000}
    },
    "Sales": { ... }
}
- 3 departments, 2-3 employees each
- Calculate total salary per department
- Find highest paid employee overall
- Count employees per department
- List all seniors

Part 8: Merge and Update
Given two dicts:
dict1 = {"a": 1, "b": 2, "c": 3}
dict2 = {"b": 20, "d": 4, "e": 5}
- Merge keeping dict2 values for conflicts
- Merge keeping dict1 values for conflicts
- Merge summing values for conflicts
- Find common keys
- Find unique keys in each dict

Part 9: Dictionary Methods Practice
Given dict: {"apple": 5, "banana": 3, "orange": 7, "grape": 2}
- Use get() with default value
- Use setdefault() to add new item if not exists
- Use pop() to remove item
- Use popitem() to remove last item
- Use update() to add multiple items
- Use clear() on a copy

Part 10: Real-World Application - Shopping Cart
Create shopping cart system:
- Add item: cart["item_name"] = {"price": x, "quantity": y}
- Update quantity
- Remove item
- Calculate subtotal per item
- Calculate total
- Apply 10% discount if total > $100
- Print itemized receipt

BONUS CHALLENGES:
-----------------

Bonus 1: Invert Dictionary
Given: {"a": 1, "b": 2, "c": 1, "d": 3}
Create: {1: ["a", "c"], 2: ["b"], 3: ["d"]}
(Group keys by value)

Bonus 2: Deep Merge
Merge nested dictionaries recursively:
dict1 = {"a": {"x": 1, "y": 2}, "b": 3}
dict2 = {"a": {"y": 20, "z": 30}, "c": 4}
Result: {"a": {"x": 1, "y": 20, "z": 30}, "b": 3, "c": 4}

Bonus 3: Dictionary Sorting
Given grades dict, sort by:
- Keys (student names) alphabetically
- Values (grades) highest to lowest
- Create function sort_dict(d, by_key=True, reverse=False)

HINTS:
------
1. Use .get() to avoid KeyError
2. Use .items() for key-value iteration
3. Dict comprehensions for transformations
4. defaultdict for automatic initialization
5. Counter for frequency counting
"""

# YOUR CODE HERE

# Part 1: Basic Dictionary Operations
print("="*60)
print("PART 1: BASIC DICTIONARY OPERATIONS")
print("="*60)

# TODO: Implement basic operations

# Continue with remaining parts...
