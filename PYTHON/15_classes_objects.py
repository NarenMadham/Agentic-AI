"""
CONCEPT 15: OBJECT-ORIENTED PROGRAMMING (OOP) - CLASSES & OBJECTS
===================================================================

Object-Oriented Programming is a paradigm that organizes code into
objects that contain both data (attributes) and behavior (methods).

KEY POINTS TO REMEMBER:
-----------------------
1. Classes are blueprints for creating objects
2. Objects are instances of classes
3. __init__() is the constructor method
4. self refers to the instance itself
5. Instance variables belong to objects
6. Class variables are shared across all instances
7. Methods are functions that belong to a class
8. Encapsulation: bundle data and methods together
"""

# ============================================================================
# SECTION 1: CREATING CLASSES AND OBJECTS
# ============================================================================
print("="*60)
print("CREATING CLASSES AND OBJECTS")
print("="*60)

# Define a simple class
class Dog:
    """A simple Dog class"""
    
    def __init__(self, name, age):
        """Initialize dog with name and age"""
        self.name = name
        self.age = age
    
    def bark(self):
        """Make the dog bark"""
        return f"{self.name} says Woof!"
    
    def get_info(self):
        """Return dog information"""
        return f"{self.name} is {self.age} years old"

# Create objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(f"Dog 1: {dog1.get_info()}")
print(f"Dog 1: {dog1.bark()}")
print(f"Dog 2: {dog2.get_info()}")
print(f"Dog 2: {dog2.bark()}")

# ============================================================================
# SECTION 2: INSTANCE VS CLASS VARIABLES
# ============================================================================
print("\n" + "="*60)
print("INSTANCE VS CLASS VARIABLES")
print("="*60)

class Employee:
    """Employee class with instance and class variables"""
    
    # Class variable (shared by all instances)
    company_name = "TechCorp"
    employee_count = 0
    
    def __init__(self, name, salary):
        # Instance variables (unique to each instance)
        self.name = name
        self.salary = salary
        Employee.employee_count += 1
    
    def get_info(self):
        return f"{self.name} works at {Employee.company_name}"

# Create employees
emp1 = Employee("Alice", 75000)
emp2 = Employee("Bob", 80000)

print(f"Employee 1: {emp1.get_info()}")
print(f"Employee 2: {emp2.get_info()}")
print(f"Total employees: {Employee.employee_count}")

# Modify class variable
Employee.company_name = "NewTech"
print(f"\nAfter company name change:")
print(f"Employee 1: {emp1.get_info()}")
print(f"Employee 2: {emp2.get_info()}")

# ============================================================================
# SECTION 3: METHODS
# ============================================================================
print("\n" + "="*60)
print("METHODS")
print("="*60)

class BankAccount:
    """Bank account with various methods"""
    
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance
        self.transactions = []
    
    def deposit(self, amount):
        """Deposit money"""
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposit: +${amount}")
            return f"Deposited ${amount}. New balance: ${self.balance}"
        return "Invalid deposit amount"
    
    def withdraw(self, amount):
        """Withdraw money"""
        if amount > self.balance:
            return "Insufficient funds"
        if amount > 0:
            self.balance -= amount
            self.transactions.append(f"Withdrawal: -${amount}")
            return f"Withdrew ${amount}. New balance: ${self.balance}"
        return "Invalid withdrawal amount"
    
    def get_balance(self):
        """Get current balance"""
        return self.balance
    
    def get_transactions(self):
        """Get transaction history"""
        return self.transactions

# Use the bank account
account = BankAccount("12345", 1000)
print(f"Initial balance: ${account.get_balance()}")
print(account.deposit(500))
print(account.withdraw(200))
print(account.withdraw(2000))
print(f"\nTransaction history:")
for transaction in account.get_transactions():
    print(f"  {transaction}")

# ============================================================================
# SECTION 4: STRING REPRESENTATION
# ============================================================================
print("\n" + "="*60)
print("STRING REPRESENTATION (__str__ and __repr__)")
print("="*60)

class Book:
    """Book class with string representations"""
    
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def __str__(self):
        """User-friendly string representation"""
        return f"'{self.title}' by {self.author} ({self.year})"
    
    def __repr__(self):
        """Developer-friendly representation"""
        return f"Book('{self.title}', '{self.author}', {self.year})"

book = Book("1984", "George Orwell", 1949)
print(f"str(book): {str(book)}")
print(f"repr(book): {repr(book)}")
print(f"print(book): {book}")

# ============================================================================
# SECTION 5: CLASS METHODS AND STATIC METHODS
# ============================================================================
print("\n" + "="*60)
print("CLASS METHODS AND STATIC METHODS")
print("="*60)

class Pizza:
    """Pizza class with different method types"""
    
    def __init__(self, ingredients):
        self.ingredients = ingredients
    
    def __str__(self):
        return f"Pizza with {', '.join(self.ingredients)}"
    
    @classmethod
    def margherita(cls):
        """Class method: creates margherita pizza"""
        return cls(["mozzarella", "tomatoes", "basil"])
    
    @classmethod
    def pepperoni(cls):
        """Class method: creates pepperoni pizza"""
        return cls(["mozzarella", "pepperoni"])
    
    @staticmethod
    def is_vegetarian(ingredients):
        """Static method: check if ingredients are vegetarian"""
        meat_items = ["pepperoni", "sausage", "bacon", "ham"]
        return not any(item in meat_items for item in ingredients)

# Using class methods
pizza1 = Pizza.margherita()
pizza2 = Pizza.pepperoni()
pizza3 = Pizza(["mozzarella", "mushrooms", "peppers"])

print(f"Pizza 1: {pizza1}")
print(f"Pizza 2: {pizza2}")
print(f"Pizza 3: {pizza3}")

# Using static method
print(f"\nPizza 1 vegetarian: {Pizza.is_vegetarian(pizza1.ingredients)}")
print(f"Pizza 2 vegetarian: {Pizza.is_vegetarian(pizza2.ingredients)}")
print(f"Pizza 3 vegetarian: {Pizza.is_vegetarian(pizza3.ingredients)}")

# ============================================================================
# SECTION 6: PROPERTY DECORATORS
# ============================================================================
print("\n" + "="*60)
print("PROPERTY DECORATORS")
print("="*60)

class Temperature:
    """Temperature class with property decorators"""
    
    def __init__(self, celsius=0):
        self._celsius = celsius
    
    @property
    def celsius(self):
        """Get temperature in Celsius"""
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        """Set temperature in Celsius"""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value
    
    @property
    def fahrenheit(self):
        """Get temperature in Fahrenheit"""
        return (self._celsius * 9/5) + 32
    
    @fahrenheit.setter
    def fahrenheit(self, value):
        """Set temperature in Fahrenheit"""
        self.celsius = (value - 32) * 5/9

temp = Temperature(25)
print(f"Temperature: {temp.celsius}°C = {temp.fahrenheit}°F")

temp.celsius = 30
print(f"After setting to 30°C: {temp.fahrenheit}°F")

temp.fahrenheit = 212
print(f"After setting to 212°F: {temp.celsius}°C")

# ============================================================================
# SECTION 7: MAGIC METHODS (DUNDER METHODS)
# ============================================================================
print("\n" + "="*60)
print("MAGIC METHODS")
print("="*60)

class Vector:
    """2D Vector with magic methods"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __add__(self, other):
        """Vector addition"""
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        """Vector subtraction"""
        return Vector(self.x - other.x, self.y - other.y)
    
    def __mul__(self, scalar):
        """Scalar multiplication"""
        return Vector(self.x * scalar, self.y * scalar)
    
    def __eq__(self, other):
        """Equality comparison"""
        return self.x == other.x and self.y == other.y
    
    def __len__(self):
        """Vector magnitude"""
        return int((self.x**2 + self.y**2)**0.5)

v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1 = {v1}")
print(f"v2 = {v2}")
print(f"v1 + v2 = {v1 + v2}")
print(f"v1 - v2 = {v1 - v2}")
print(f"v1 * 2 = {v1 * 2}")
print(f"v1 == v2: {v1 == v2}")
print(f"len(v1): {len(v1)}")

# ============================================================================
# SECTION 8: COMPOSITION
# ============================================================================
print("\n" + "="*60)
print("COMPOSITION (HAS-A RELATIONSHIP)")
print("="*60)

class Engine:
    """Engine class"""
    def __init__(self, horsepower):
        self.horsepower = horsepower
    
    def start(self):
        return f"Engine with {self.horsepower}hp started"

class Car:
    """Car class that HAS-A Engine"""
    def __init__(self, make, model, horsepower):
        self.make = make
        self.model = model
        self.engine = Engine(horsepower)  # Composition
    
    def start(self):
        engine_msg = self.engine.start()
        return f"{self.make} {self.model}: {engine_msg}"

car = Car("Toyota", "Camry", 200)
print(car.start())

# ============================================================================
# SECTION 9: PRIVATE ATTRIBUTES
# ============================================================================
print("\n" + "="*60)
print("PRIVATE ATTRIBUTES (CONVENTION)")
print("="*60)

class SecretVault:
    """Vault with private attributes"""
    
    def __init__(self, secret):
        self._private = "semi-private"     # Convention: internal use
        self.__very_private = secret        # Name mangling
    
    def reveal_secret(self, password):
        """Access private attribute with password"""
        if password == "1234":
            return self.__very_private
        return "Access denied"
    
    def get_private(self):
        return self._private

vault = SecretVault("treasure")
print(f"Semi-private: {vault.get_private()}")
print(f"Access secret with correct password: {vault.reveal_secret('1234')}")
print(f"Access secret with wrong password: {vault.reveal_secret('wrong')}")

# Name mangling makes __very_private harder to access
# print(vault.__very_private)  # Would raise AttributeError
print(f"Accessing via name mangling: {vault._SecretVault__very_private}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example: Student Management System
class Student:
    """Student class"""
    
    student_count = 0
    
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = {}
        Student.student_count += 1
    
    def add_grade(self, subject, grade):
        """Add a grade for a subject"""
        self.grades[subject] = grade
    
    def get_average(self):
        """Calculate average grade"""
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)
    
    def __str__(self):
        avg = self.get_average()
        return f"Student {self.name} (ID: {self.student_id}) - Average: {avg:.2f}"

# Create students
alice = Student("Alice", "S001")
alice.add_grade("Math", 95)
alice.add_grade("Science", 88)
alice.add_grade("English", 92)

bob = Student("Bob", "S002")
bob.add_grade("Math", 78)
bob.add_grade("Science", 85)
bob.add_grade("English", 80)

print(alice)
print(bob)
print(f"\nTotal students: {Student.student_count}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Classes are blueprints, objects are instances")
print("2. __init__() initializes objects")
print("3. self refers to the instance")
print("4. Instance variables are unique to each object")
print("5. Class variables are shared across all instances")
print("6. Use @property for computed attributes")
print("7. Magic methods enable operator overloading")
print("8. Composition: objects containing other objects")
print("="*60)
