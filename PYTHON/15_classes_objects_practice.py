"""
PRACTICE CHALLENGE: CLASSES & OBJECTS
======================================

TASK: Build Object-Oriented Programs

Practice creating and using classes and objects.

REQUIREMENTS:
-------------

Part 1: Basic Class Creation
Create a Rectangle class:
- Attributes: width, height
- Methods: area(), perimeter(), is_square()
- String representation
Create multiple rectangles and test all methods

Part 2: Bank Account System
Create BankAccount class:
- Attributes: account_number, owner, balance
- Methods: deposit(), withdraw(), get_balance()
- Track transaction history
- Prevent negative balance
- Print account statement

Part 3: Student Grade Manager
Create Student class:
- Attributes: name, student_id, grades (dict)
- Methods: add_grade(), get_average(), get_letter_grade()
- Class variable to track total students
- __str__() representation
Create class roster of 5 students

Part 4: Shopping Cart
Create Product and ShoppingCart classes:

Product:
- Attributes: name, price, quantity
- Calculate total price

ShoppingCart:
- Add/remove products
- Calculate total
- Apply discount
- Generate receipt

Part 5: Library System
Create Book and Library classes:

Book:
- Attributes: title, author, isbn, available
- Methods: checkout(), return_book()

Library:
- Collection of books
- Methods: add_book(), find_book(), list_available()
- Track checked out books

Part 6: Temperature Converter
Create Temperature class:
- Store in Celsius
- Properties for celsius, fahrenheit, kelvin
- Setters that convert from any scale
- Comparison methods (__eq__, __lt__, __gt__)
- String representation

Part 7: Vector Mathematics
Create Vector2D class:
- Attributes: x, y
- Magic methods: __add__, __sub__, __mul__
- Methods: magnitude(), normalize(), dot_product()
- __str__() and __repr__()
Test with vector operations

Part 8: Employee Management
Create Employee class:
- Attributes: name, employee_id, salary, department
- Class variable: company_name
- Class method: from_string() to parse "Name,ID,Salary,Dept"
- Static method: is_valid_id()
- Method: give_raise(percentage)

Part 9: Inventory System
Create InventoryItem class:
- Attributes: name, sku, quantity, price
- Methods: restock(), sell(), is_low_stock()
- Property: total_value
- Class to track all items
- Generate inventory report

Part 10: Game Character
Create Character class:
- Attributes: name, health, attack, defense
- Methods: take_damage(), heal(), attack_enemy()
- Property: is_alive
- __str__() for character stats
Simulate battle between two characters

BONUS CHALLENGES:
-----------------

Bonus 1: Class Relationships
Create School system:
- Teacher class
- Student class  
- Course class (has teacher and students)
- Enrollment system

Bonus 2: Card Game
Create:
- Card class (suit, rank)
- Deck class (52 cards)
- Methods: shuffle(), deal(), sort()
- Hand class for player
Simulate dealing poker hands

Bonus 3: Restaurant Order System
Create:
- MenuItem class
- Order class
- Restaurant class
- Calculate bill with tax and tip
- Track daily sales

HINTS:
------
1. Use __init__() to initialize objects
2. self refers to the instance
3. Use @property for computed values
4. Class variables for shared data
5. Magic methods for special behavior
"""

# YOUR CODE HERE

# Part 1: Basic Class Creation
print("="*60)
print("PART 1: BASIC CLASS CREATION")
print("="*60)

class Rectangle:
    """Rectangle class with width and height"""
    # TODO: Implement Rectangle class
    pass

# Test Rectangle class
# rect1 = Rectangle(5, 10)
# rect2 = Rectangle(7, 7)

# Part 2: Bank Account System
print("\n" + "="*60)
print("PART 2: BANK ACCOUNT SYSTEM")
print("="*60)

class BankAccount:
    """Bank account with deposits and withdrawals"""
    # TODO: Implement BankAccount class
    pass

# Continue with remaining parts...
