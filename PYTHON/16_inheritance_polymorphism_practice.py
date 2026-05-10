"""
PRACTICE CHALLENGE: INHERITANCE & POLYMORPHISM
===============================================

TASK: Master Object-Oriented Design

Practice inheritance, polymorphism, and class hierarchies.

REQUIREMENTS:
-------------

Part 1: Basic Inheritance
Create Animal hierarchy:
- Animal (base): name, age, make_sound()
- Dog (extends Animal): breed, bark()
- Cat (extends Animal): color, meow()
- Override make_sound() in each
Test with multiple animals

Part 2: Employee System
Create employee hierarchy:
- Employee: name, id, salary, calculate_pay()
- Manager: team_size, bonus based on team
- Developer: programming_languages, bonus per language
- Intern: hourly_rate, calculate_pay() different
Calculate monthly pay for each

Part 3: Shape Polymorphism
Create Shape hierarchy:
- Shape (abstract): area(), perimeter()
- Rectangle, Circle, Triangle
- Create list of mixed shapes
- Calculate total area of all shapes

Part 4: Vehicle Inheritance
Create:
- Vehicle: make, model, year, start(), stop()
- Car: num_doors, trunk_space
- Motorcycle: has_sidecar
- Truck: cargo_capacity, max_load
Implement appropriate methods for each

Part 5: Bank Account Hierarchy
Create:
- BankAccount: balance, deposit(), withdraw()
- SavingsAccount: interest_rate, calculate_interest()
- CheckingAccount: overdraft_limit, allow negative
- InvestmentAccount: risk_level, expected_return()

Part 6: Abstract Base Classes
Create payment system:
- PaymentMethod (abstract): process(), refund()
- CreditCard: process with card number
- DebitCard: check balance before process
- Cash: exact amount only
Implement complete payment flow

Part 7: Multiple Inheritance
Create:
- Flyer mixin: fly()
- Swimmer mixin: swim()
- Walker mixin: walk()
Create animals with different abilities:
- Duck (fly, swim, walk)
- Fish (swim only)
- Bird (fly, walk)

Part 8: Method Resolution Order
Create complex hierarchy:
```
      A
     / \
    B   C
     \ /
      D
```
- Add method() to each class
- Check D's MRO
- Understand method resolution

Part 9: Composition vs Inheritance
Create Computer class using composition:
- CPU class
- RAM class  
- Storage class
Computer HAS-A CPU, RAM, Storage
vs
Computer inheriting from Electronics

Part 10: Real-World Application
Create Library Management System:
- LibraryItem (abstract): title, author, check_out(), return_item()
- Book: pages, genre
- Magazine: issue_number, publication_date
- DVD: duration, rating
- Library class to manage all items

BONUS CHALLENGES:
-----------------

Bonus 1: Game Character System
Create RPG character hierarchy:
- Character (base): health, attack, defend()
- Warrior: heavy_attack(), shield_block()
- Mage: cast_spell(), mana
- Archer: shoot_arrow(), dodge()
Simulate battle system

Bonus 2: University System
Create:
- Person (base)
- Student: courses, gpa
- Professor: department, courses_taught
- TeachingAssistant (Student + Employee)
Use multiple inheritance properly

Bonus 3: E-commerce System
Create:
- Product (abstract)
- PhysicalProduct: weight, dimensions, shipping_cost()
- DigitalProduct: file_size, download_link()
- SubscriptionProduct: duration, renewal_price()
- ShoppingCart to handle all product types

HINTS:
------
1. Use super() to call parent methods
2. Abstract classes define interfaces
3. isinstance() for type checking
4. Polymorphism enables flexible code
5. Composition often better than deep inheritance
"""

# YOUR CODE HERE

# Part 1: Basic Inheritance
print("="*60)
print("PART 1: BASIC INHERITANCE")
print("="*60)

class Animal:
    """Base animal class"""
    # TODO: Implement Animal class
    pass

class Dog(Animal):
    """Dog extends Animal"""
    # TODO: Implement Dog class
    pass

# Continue with remaining parts...
