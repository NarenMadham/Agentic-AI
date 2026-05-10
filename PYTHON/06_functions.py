"""
CONCEPT 6: FUNCTIONS
====================

Functions are reusable blocks of code that perform specific tasks.
They are fundamental to writing organized, maintainable, and DRY
(Don't Repeat Yourself) code.

KEY POINTS TO REMEMBER:
-----------------------
1. Functions are defined with 'def' keyword
2. Parameters are inputs to functions
3. return statement sends values back to caller
4. Functions can have default parameter values
5. *args allows variable number of positional arguments
6. **kwargs allows variable number of keyword arguments
7. Docstrings document what functions do
8. Scope: variables inside functions are local
9. Functions are first-class objects in Python
"""

# ============================================================================
# SECTION 1: BASIC FUNCTION DEFINITION
# ============================================================================
print("="*60)
print("BASIC FUNCTIONS")
print("="*60)

# Simple function with no parameters
def greet():
    print("Hello, World!")

greet()  # Call the function

# Function with parameter
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Alice")
greet_person("Bob")

# Function with multiple parameters
def add_numbers(a, b):
    result = a + b
    print(f"{a} + {b} = {result}")

add_numbers(5, 3)
add_numbers(10, 20)

# ============================================================================
# SECTION 2: RETURN STATEMENT
# ============================================================================
print("\n" + "="*60)
print("RETURN STATEMENT")
print("="*60)

# Function that returns a value
def multiply(a, b):
    return a * b

result = multiply(4, 5)
print(f"4 × 5 = {result}")

# Using return value in expressions
print(f"Double of multiply(3, 7) = {multiply(3, 7) * 2}")

# Function with multiple return points
def absolute_value(number):
    if number < 0:
        return -number
    else:
        return number

print(f"Absolute value of -15: {absolute_value(-15)}")
print(f"Absolute value of 15: {absolute_value(15)}")

# Returning multiple values (actually a tuple)
def get_min_max(numbers):
    return min(numbers), max(numbers)

min_val, max_val = get_min_max([5, 2, 9, 1, 7])
print(f"Min: {min_val}, Max: {max_val}")

# ============================================================================
# SECTION 3: DEFAULT PARAMETERS
# ============================================================================
print("\n" + "="*60)
print("DEFAULT PARAMETERS")
print("="*60)

# Parameters with default values
def power(base, exponent=2):
    return base ** exponent

print(f"5² = {power(5)}")           # Uses default exponent=2
print(f"2³ = {power(2, 3)}")        # Overrides default
print(f"10⁴ = {power(10, 4)}")

# Multiple default parameters
def create_profile(name, age=None, city="Unknown"):
    print(f"Name: {name}")
    print(f"Age: {age if age else 'Not provided'}")
    print(f"City: {city}")
    print()

create_profile("Alice", 25, "New York")
create_profile("Bob", city="London")
create_profile("Charlie")

# ============================================================================
# SECTION 4: KEYWORD ARGUMENTS
# ============================================================================
print("\n" + "="*60)
print("KEYWORD ARGUMENTS")
print("="*60)

# Calling with keyword arguments
def describe_pet(animal, name, age):
    print(f"I have a {animal} named {name}, age {age}")

# Positional arguments
describe_pet("dog", "Buddy", 3)

# Keyword arguments (order doesn't matter)
describe_pet(name="Whiskers", age=2, animal="cat")

# Mix of positional and keyword
describe_pet("hamster", name="Fuzzy", age=1)

# ============================================================================
# SECTION 5: *ARGS - VARIABLE POSITIONAL ARGUMENTS
# ============================================================================
print("\n" + "="*60)
print("*ARGS - VARIABLE ARGUMENTS")
print("="*60)

# Accept any number of positional arguments
def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(f"Sum of 1, 2, 3: {sum_all(1, 2, 3)}")
print(f"Sum of 1, 2, 3, 4, 5: {sum_all(1, 2, 3, 4, 5)}")
print(f"Sum of 10, 20: {sum_all(10, 20)}")

# Another example
def print_friends(*friends):
    print(f"My friends: {', '.join(friends)}")

print_friends("Alice", "Bob", "Charlie")
print_friends("Diana", "Eve")

# ============================================================================
# SECTION 6: **KWARGS - VARIABLE KEYWORD ARGUMENTS
# ============================================================================
print("\n" + "="*60)
print("**KWARGS - KEYWORD ARGUMENTS")
print("="*60)

# Accept any number of keyword arguments
def print_info(**info):
    for key, value in info.items():
        print(f"  {key}: {value}")

print("Person 1:")
print_info(name="Alice", age=25, city="NYC")

print("\nPerson 2:")
print_info(name="Bob", occupation="Engineer", country="USA")

# Combining regular params, *args, and **kwargs
def full_function(required, *args, default="value", **kwargs):
    print(f"Required: {required}")
    print(f"Args: {args}")
    print(f"Default: {default}")
    print(f"Kwargs: {kwargs}")

print("\nCombined function:")
full_function("must_provide", 1, 2, 3, default="changed", extra="data", more="info")

# ============================================================================
# SECTION 7: DOCSTRINGS
# ============================================================================
print("\n" + "="*60)
print("DOCSTRINGS - DOCUMENTING FUNCTIONS")
print("="*60)

def calculate_area(length, width):
    """
    Calculate the area of a rectangle.
    
    Parameters:
    length (float): The length of the rectangle
    width (float): The width of the rectangle
    
    Returns:
    float: The area of the rectangle
    """
    return length * width

area = calculate_area(5, 3)
print(f"Area: {area}")
print(f"\nDocstring:\n{calculate_area.__doc__}")

# ============================================================================
# SECTION 8: SCOPE - LOCAL VS GLOBAL
# ============================================================================
print("\n" + "="*60)
print("VARIABLE SCOPE")
print("="*60)

# Global variable
global_var = "I'm global"

def scope_demo():
    # Local variable
    local_var = "I'm local"
    print(f"Inside function: {global_var}")
    print(f"Inside function: {local_var}")

scope_demo()
print(f"Outside function: {global_var}")
# print(local_var)  # This would cause an error!

# Modifying global variables
counter = 0

def increment():
    global counter  # Declare we want to modify global
    counter += 1
    print(f"Counter: {counter}")

increment()
increment()
increment()

# ============================================================================
# SECTION 9: LAMBDA FUNCTIONS (ANONYMOUS FUNCTIONS)
# ============================================================================
print("\n" + "="*60)
print("LAMBDA FUNCTIONS")
print("="*60)

# Lambda: small anonymous function
square = lambda x: x ** 2
print(f"Square of 5: {square(5)}")

# Lambda with multiple parameters
add = lambda x, y: x + y
print(f"3 + 7 = {add(3, 7)}")

# Using lambda with built-in functions
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(f"Original: {numbers}")
print(f"Squared: {squared}")

# Filter with lambda
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {even_numbers}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Temperature converter
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

temp_c = 25
temp_f = celsius_to_fahrenheit(temp_c)
print(f"{temp_c}°C = {temp_f}°F")

temp_f = 77
temp_c = fahrenheit_to_celsius(temp_f)
print(f"{temp_f}°F = {temp_c:.1f}°C")

# Example 2: Grade calculator
def calculate_grade(score):
    """Return letter grade based on score"""
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

print(f"\nScore 85 = Grade {calculate_grade(85)}")
print(f"Score 72 = Grade {calculate_grade(72)}")

# Example 3: Palindrome checker
def is_palindrome(text):
    """Check if text is a palindrome"""
    text = text.lower().replace(" ", "")
    return text == text[::-1]

print(f"\n'racecar' is palindrome: {is_palindrome('racecar')}")
print(f"'hello' is palindrome: {is_palindrome('hello')}")
print(f"'A man a plan a canal Panama' is palindrome: {is_palindrome('A man a plan a canal Panama')}")

# Example 4: Factorial with recursion
def factorial(n):
    """Calculate factorial recursively"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"\nFactorial of 5: {factorial(5)}")
print(f"Factorial of 7: {factorial(7)}")

# Example 5: List statistics
def get_statistics(numbers):
    """Return min, max, average of a list"""
    if not numbers:
        return None, None, None
    
    total = sum(numbers)
    count = len(numbers)
    avg = total / count
    
    return min(numbers), max(numbers), avg

data = [23, 45, 12, 67, 34, 89, 56]
min_val, max_val, avg_val = get_statistics(data)
print(f"\nData: {data}")
print(f"Min: {min_val}, Max: {max_val}, Avg: {avg_val:.2f}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Functions make code reusable and organized")
print("2. Use 'return' to send values back to caller")
print("3. Default parameters provide flexibility")
print("4. *args and **kwargs handle variable arguments")
print("5. Docstrings document function behavior")
print("6. Variables inside functions are local by default")
print("7. Lambda functions are useful for simple operations")
print("="*60)
