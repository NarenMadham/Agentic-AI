"""
CONCEPT 16: INHERITANCE & POLYMORPHISM
=======================================

Inheritance allows classes to inherit attributes and methods from parent
classes. Polymorphism enables objects of different types to be treated
similarly through a common interface.

KEY POINTS TO REMEMBER:
-----------------------
1. Inheritance: child class inherits from parent class
2. super() calls parent class methods
3. Method overriding: child redefines parent methods
4. Polymorphism: same interface, different implementations
5. Multiple inheritance: inherit from multiple parents
6. isinstance() and issubclass() for type checking
7. Abstract base classes define interfaces
8. Composition often better than inheritance
"""

# ============================================================================
# SECTION 1: BASIC INHERITANCE
# ============================================================================
print("="*60)
print("BASIC INHERITANCE")
print("="*60)

# Parent class
class Animal:
    """Base Animal class"""
    
    def __init__(self, name, species):
        self.name = name
        self.species = species
    
    def make_sound(self):
        return "Some generic sound"
    
    def info(self):
        return f"{self.name} is a {self.species}"

# Child classes
class Dog(Animal):
    """Dog inherits from Animal"""
    
    def __init__(self, name, breed):
        super().__init__(name, "Dog")  # Call parent constructor
        self.breed = breed
    
    def make_sound(self):  # Override parent method
        return "Woof!"
    
    def fetch(self):
        return f"{self.name} is fetching!"

class Cat(Animal):
    """Cat inherits from Animal"""
    
    def __init__(self, name, color):
        super().__init__(name, "Cat")
        self.color = color
    
    def make_sound(self):  # Override
        return "Meow!"
    
    def scratch(self):
        return f"{self.name} is scratching!"

# Create objects
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers", "Orange")

print(dog.info())
print(f"Sound: {dog.make_sound()}")
print(dog.fetch())

print(f"\n{cat.info()}")
print(f"Sound: {cat.make_sound()}")
print(cat.scratch())

# ============================================================================
# SECTION 2: SUPER() METHOD
# ============================================================================
print("\n" + "="*60)
print("USING super()")
print("="*60)

class Vehicle:
    """Base vehicle class"""
    
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    
    def info(self):
        return f"{self.year} {self.make} {self.model}"

class Car(Vehicle):
    """Car class extends Vehicle"""
    
    def __init__(self, make, model, year, num_doors):
        super().__init__(make, model, year)
        self.num_doors = num_doors
    
    def info(self):
        base_info = super().info()  # Call parent method
        return f"{base_info} with {self.num_doors} doors"

class ElectricCar(Car):
    """Electric car extends Car"""
    
    def __init__(self, make, model, year, num_doors, battery_size):
        super().__init__(make, model, year, num_doors)
        self.battery_size = battery_size
    
    def info(self):
        base_info = super().info()
        return f"{base_info} and {self.battery_size}kWh battery"

car = Car("Toyota", "Camry", 2024, 4)
ecar = ElectricCar("Tesla", "Model 3", 2024, 4, 75)

print(car.info())
print(ecar.info())

# ============================================================================
# SECTION 3: POLYMORPHISM
# ============================================================================
print("\n" + "="*60)
print("POLYMORPHISM")
print("="*60)

class Shape:
    """Base shape class"""
    
    def area(self):
        raise NotImplementedError("Subclass must implement area()")
    
    def perimeter(self):
        raise NotImplementedError("Subclass must implement perimeter()")

class Rectangle(Shape):
    """Rectangle shape"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    """Circle shape"""
    
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

class Triangle(Shape):
    """Triangle shape"""
    
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        # Heron's formula
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
    
    def perimeter(self):
        return self.a + self.b + self.c

# Polymorphism in action - same interface, different implementations
shapes = [
    Rectangle(5, 10),
    Circle(7),
    Triangle(3, 4, 5)
]

print("Shape areas and perimeters:")
for i, shape in enumerate(shapes, 1):
    print(f"Shape {i}: Area = {shape.area():.2f}, Perimeter = {shape.perimeter():.2f}")

# ============================================================================
# SECTION 4: MULTIPLE INHERITANCE
# ============================================================================
print("\n" + "="*60)
print("MULTIPLE INHERITANCE")
print("="*60)

class Flyer:
    """Mixin for flying ability"""
    
    def fly(self):
        return f"{self.__class__.__name__} is flying!"

class Swimmer:
    """Mixin for swimming ability"""
    
    def swim(self):
        return f"{self.__class__.__name__} is swimming!"

class Duck(Animal, Flyer, Swimmer):
    """Duck can fly and swim"""
    
    def __init__(self, name):
        super().__init__(name, "Duck")
    
    def make_sound(self):
        return "Quack!"

class Penguin(Animal, Swimmer):
    """Penguin can only swim"""
    
    def __init__(self, name):
        super().__init__(name, "Penguin")
    
    def make_sound(self):
        return "Honk!"

duck = Duck("Donald")
penguin = Penguin("Pingu")

print(duck.info())
print(duck.make_sound())
print(duck.fly())
print(duck.swim())

print(f"\n{penguin.info()}")
print(penguin.make_sound())
print(penguin.swim())
# print(penguin.fly())  # Would raise AttributeError

# ============================================================================
# SECTION 5: METHOD RESOLUTION ORDER (MRO)
# ============================================================================
print("\n" + "="*60)
print("METHOD RESOLUTION ORDER")
print("="*60)

class A:
    def method(self):
        return "A's method"

class B(A):
    def method(self):
        return "B's method"

class C(A):
    def method(self):
        return "C's method"

class D(B, C):
    pass

d = D()
print(f"D.method(): {d.method()}")
print(f"MRO: {[cls.__name__ for cls in D.__mro__]}")

# ============================================================================
# SECTION 6: ABSTRACT BASE CLASSES
# ============================================================================
print("\n" + "="*60)
print("ABSTRACT BASE CLASSES")
print("="*60)

from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    """Abstract base class for payment methods"""
    
    @abstractmethod
    def process_payment(self, amount):
        """Process a payment - must be implemented by subclasses"""
        pass
    
    @abstractmethod
    def refund(self, amount):
        """Process a refund - must be implemented by subclasses"""
        pass

class CreditCard(PaymentMethod):
    """Credit card payment"""
    
    def __init__(self, card_number):
        self.card_number = card_number
    
    def process_payment(self, amount):
        return f"Charged ${amount} to credit card ending in {self.card_number[-4:]}"
    
    def refund(self, amount):
        return f"Refunded ${amount} to credit card ending in {self.card_number[-4:]}"

class PayPal(PaymentMethod):
    """PayPal payment"""
    
    def __init__(self, email):
        self.email = email
    
    def process_payment(self, amount):
        return f"Charged ${amount} to PayPal account {self.email}"
    
    def refund(self, amount):
        return f"Refunded ${amount} to PayPal account {self.email}"

# Can't instantiate abstract class
# payment = PaymentMethod()  # TypeError!

credit_card = CreditCard("1234567890123456")
paypal = PayPal("user@example.com")

payments = [credit_card, paypal]
for payment in payments:
    print(payment.process_payment(100))

# ============================================================================
# SECTION 7: TYPE CHECKING
# ============================================================================
print("\n" + "="*60)
print("TYPE CHECKING")
print("="*60)

class Employee:
    pass

class Manager(Employee):
    pass

class Developer(Employee):
    pass

emp = Employee()
mgr = Manager()
dev = Developer()

# isinstance() - check if object is instance of class
print(f"isinstance(mgr, Manager): {isinstance(mgr, Manager)}")
print(f"isinstance(mgr, Employee): {isinstance(mgr, Employee)}")
print(f"isinstance(mgr, Developer): {isinstance(mgr, Developer)}")

# issubclass() - check if class is subclass of another
print(f"\nissubclass(Manager, Employee): {issubclass(Manager, Employee)}")
print(f"issubclass(Employee, Manager): {issubclass(Employee, Manager)}")

# ============================================================================
# SECTION 8: COMPOSITION VS INHERITANCE
# ============================================================================
print("\n" + "="*60)
print("COMPOSITION VS INHERITANCE")
print("="*60)

# Composition example (HAS-A relationship)
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
    
    def start(self):
        return f"{self.horsepower}hp engine started"

class Wheels:
    def __init__(self, count):
        self.count = count
    
    def rotate(self):
        return f"{self.count} wheels rotating"

class CarComposition:
    """Car using composition"""
    
    def __init__(self, make, model, horsepower):
        self.make = make
        self.model = model
        self.engine = Engine(horsepower)  # HAS-A engine
        self.wheels = Wheels(4)           # HAS-A wheels
    
    def start(self):
        return f"{self.make} {self.model}: {self.engine.start()}, {self.wheels.rotate()}"

car = CarComposition("Honda", "Civic", 180)
print(car.start())

# ============================================================================
# SECTION 9: PROPERTY INHERITANCE
# ============================================================================
print("\n" + "="*60)
print("PROPERTY INHERITANCE")
print("="*60)

class Person:
    """Base person class"""
    
    def __init__(self, name, age):
        self._name = name
        self._age = age
    
    @property
    def name(self):
        return self._name
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

class Student(Person):
    """Student extends Person"""
    
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id
    
    @property
    def info(self):
        return f"Student {self.name}, Age {self.age}, ID: {self.student_id}"

student = Student("Alice", 20, "S001")
print(student.info)
student.age = 21
print(f"After birthday: {student.info}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example: Employee hierarchy
class Employee:
    """Base employee class"""
    
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
    
    def get_annual_bonus(self):
        return self.salary * 0.05  # 5% bonus
    
    def __str__(self):
        return f"{self.name} (ID: {self.employee_id})"

class Manager(Employee):
    """Manager with team management"""
    
    def __init__(self, name, employee_id, salary, team_size):
        super().__init__(name, employee_id, salary)
        self.team_size = team_size
    
    def get_annual_bonus(self):
        base_bonus = super().get_annual_bonus()
        team_bonus = self.team_size * 1000
        return base_bonus + team_bonus

class Developer(Employee):
    """Developer with programming skills"""
    
    def __init__(self, name, employee_id, salary, languages):
        super().__init__(name, employee_id, salary)
        self.languages = languages
    
    def get_annual_bonus(self):
        base_bonus = super().get_annual_bonus()
        language_bonus = len(self.languages) * 500
        return base_bonus + language_bonus

# Create employees
employees = [
    Manager("Alice", "M001", 100000, 5),
    Developer("Bob", "D001", 80000, ["Python", "JavaScript", "Go"]),
    Developer("Charlie", "D002", 85000, ["Java", "Kotlin"])
]

print("Employee bonuses:")
for emp in employees:
    print(f"{emp}: ${emp.get_annual_bonus():,.2f}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Inheritance: class Child(Parent)")
print("2. super() calls parent class methods")
print("3. Method overriding customizes behavior")
print("4. Polymorphism: same interface, different implementations")
print("5. ABC for defining abstract interfaces")
print("6. isinstance() and issubclass() for type checking")
print("7. Favor composition over inheritance when appropriate")
print("8. Multiple inheritance: use with caution")
print("="*60)
