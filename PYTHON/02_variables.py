"""
Concept 2: Variables in Python

A variable is a named reference to a value stored in memory.
Think of it as a labeled box that holds data.

Key Points for Variables:
1. Python is dynamically typed - variable types are inferred at runtime
2. Variables can change type during execution
3. Use descriptive names (snake_case for variables)
4. Variables are created on first assignment (no declaration needed)
5. Multiple assignments and unpacking are supported
6. Variables are references to objects, not containers
"""

# ============================================
# 1. BASIC VARIABLE ASSIGNMENT
# ============================================

# Simple assignment
name = "Alice"
age = 28
height = 5.6
is_student = True

print(f"Name: {name}, Type: {type(name)}")
print(f"Age: {age}, Type: {type(age)}")
print(f"Height: {height}, Type: {type(height)}")
print(f"Is Student: {is_student}, Type: {type(is_student)}")

print("\n" + "="*50 + "\n")


# ============================================
# 2. DYNAMIC TYPING - Variables Can Change Type
# ============================================

# Start with an integer
value = 42
print(f"Initial: {value} (type: {type(value).__name__})")

# Now change to a string
value = "Now I'm a string!"
print(f"Changed: {value} (type: {type(value).__name__})")

# Now change to a list
value = [1, 2, 3, 4, 5]
print(f"Changed again: {value} (type: {type(value).__name__})")

print("\n" + "="*50 + "\n")


# ============================================
# 3. MULTIPLE ASSIGNMENT
# ============================================

# Assign same value to multiple variables
x = y = z = 100
print(f"x={x}, y={y}, z={z}")

# Be careful! With mutable objects, they reference the same object
list1 = list2 = [1, 2, 3]
list1.append(4)
print(f"list1: {list1}")
print(f"list2: {list2}")  # Also changed! They point to the same list

print("\n" + "="*50 + "\n")


# ============================================
# 4. MULTIPLE VARIABLE ASSIGNMENT (UNPACKING)
# ============================================

# Assign multiple variables in one line
first_name, last_name, birth_year = "John", "Doe", 1990
print(f"Name: {first_name} {last_name}, Born: {birth_year}")

# Swap variables without a temp variable (Python magic!)
a, b = 5, 10
print(f"Before swap: a={a}, b={b}")
a, b = b, a
print(f"After swap: a={a}, b={b}")

# Unpacking from a list/tuple
coordinates = (3.5, 7.2, 9.1)
x, y, z = coordinates
print(f"Coordinates: x={x}, y={y}, z={z}")

print("\n" + "="*50 + "\n")


# ============================================
# 5. NAMING CONVENTIONS (PEP 8)
# ============================================

# Good variable names (snake_case, descriptive)
user_age = 25
total_price = 99.99
is_valid_email = True
max_retry_count = 3

# Constants (ALL_CAPS by convention, but not enforced)
MAX_CONNECTIONS = 100
PI = 3.14159
DATABASE_URL = "localhost:5432"

# Bad names (avoid these!)
# x = 25  # Not descriptive
# userData = 30  # camelCase (use for JavaScript, not Python)
# 1st_name = "Bob"  # Can't start with a number!

print(f"User age: {user_age}")
print(f"Max connections: {MAX_CONNECTIONS}")

print("\n" + "="*50 + "\n")


# ============================================
# 6. VARIABLE SCOPE - Quick Preview
# ============================================

global_var = "I'm accessible everywhere"

def my_function():
    local_var = "I only exist inside this function"
    print(f"Inside function: {global_var}")  # Can access global
    print(f"Inside function: {local_var}")

my_function()
print(f"Outside function: {global_var}")
# print(local_var)  # This would cause an error! local_var doesn't exist here

print("\n" + "="*50 + "\n")


# ============================================
# 7. VARIABLE REFERENCES - Important Concept!
# ============================================

# Variables are references to objects, not containers
original = [1, 2, 3]
copy_reference = original  # Both point to the SAME list

copy_reference.append(4)
print(f"Original: {original}")  # Changed!
print(f"Copy: {copy_reference}")

# To create an actual copy, use .copy() or list()
original2 = [10, 20, 30]
actual_copy = original2.copy()  # Creates a new list
actual_copy.append(40)
print(f"Original2: {original2}")  # Unchanged
print(f"Actual copy: {actual_copy}")

print("\n" + "="*50 + "\n")


# ============================================
# 8. DELETING VARIABLES
# ============================================

temp_var = "I won't be here for long"
print(f"Before deletion: {temp_var}")

del temp_var  # Remove the variable from memory
# print(temp_var)  # This would cause a NameError!

print("Variable deleted successfully!")

print("\n" + "="*50 + "\n")


# ============================================
# 9. TYPE CHECKING AND CONVERSION
# ============================================

# Check type
number = 42
print(f"Is {number} an int
eger? {isinstance(number, int)}")
print(f"Is {number} a string? {isinstance(number, str)}")

# Type conversion (casting)
str_number = "123"
int_number = int(str_number)  # Convert string to int
float_number = float(str_number)  # Convert string to float

print(f"String: '{str_number}' (type: {type(str_number).__name__})")
print(f"Integer: {int_number} (type: {type(int_number).__name__})")
print(f"Float: {float_number} (type: {type(float_number).__name__})")

# Be careful with conversions!
# int("hello")  # This would raise ValueError!
# int("3.14")   # This would also raise ValueError! (use float() first)

print("\n" + "="*50 + "\n")


# ============================================
# 10. SPECIAL ASSIGNMENT OPERATORS
# ============================================

counter = 10
print(f"Initial counter: {counter}")

counter += 5  # Same as: counter = counter + 5
print(f"After += 5: {counter}")

counter -= 3  # Same as: counter = counter - 3
print(f"After -= 3: {counter}")

counter *= 2  # Same as: counter = counter * 2
print(f"After *= 2: {counter}")

counter //= 4  # Integer division
print(f"After //= 4: {counter}")

# Works with strings too!
message = "Hello"
message += " World"  # Concatenation
print(f"Concatenated: {message}")

print("\n" + "="*50 + "\n")

print("🎉 Concept 2 Complete! You now understand Python variables!")
