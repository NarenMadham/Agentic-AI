"""
CONCEPT 3: BASIC DATATYPES IN PYTHON
=====================================

After learning about variables, we need to understand what TYPE of data
those variables can store. Python has several built-in data types that
are fundamental to writing any program.

KEY POINTS TO REMEMBER:
-----------------------
1. Python is DYNAMICALLY TYPED - you don't declare types explicitly
2. Python is STRONGLY TYPED - you can't perform invalid operations on types
3. Everything in Python is an object (including basic types)
4. Use type() function to check the type of any value
5. Type conversion (casting) allows you to convert between compatible types

BASIC DATA TYPES:
-----------------
1. int      - Integer numbers (whole numbers)
2. float    - Floating-point numbers (decimals)
3. str      - Strings (text)
4. bool     - Boolean (True/False)
5. NoneType - Represents absence of value (None)
"""

# ============================================================================
# SECTION 1: INTEGER (int)
# ============================================================================
print("="*60)
print("INTEGERS (int)")
print("="*60)

# Integers are whole numbers without decimal points
age = 25
year = 2024
negative_num = -42
big_number = 1000000

print(f"Age: {age}, Type: {type(age)}")
print(f"Year: {year}, Type: {type(year)}")
print(f"Negative: {negative_num}, Type: {type(negative_num)}")
print(f"Big number: {big_number}, Type: {type(big_number)}")

# Python integers have UNLIMITED precision (no overflow!)
huge_number = 99999999999999999999999999999999999999
print(f"\nHuge number: {huge_number}")
print(f"Type: {type(huge_number)}")

# Different number systems
binary = 0b1010      # Binary (base 2) - prefix 0b
octal = 0o12         # Octal (base 8) - prefix 0o
hexadecimal = 0xA    # Hexadecimal (base 16) - prefix 0x

print(f"\nBinary 0b1010 = {binary}")
print(f"Octal 0o12 = {octal}")
print(f"Hexadecimal 0xA = {hexadecimal}")

# ============================================================================
# SECTION 2: FLOAT (float)
# ============================================================================
print("\n" + "="*60)
print("FLOATS (float)")
print("="*60)

# Floats are numbers with decimal points
price = 19.99
pi = 3.14159
temperature = -5.5

print(f"Price: {price}, Type: {type(price)}")
print(f"Pi: {pi}, Type: {type(pi)}")
print(f"Temperature: {temperature}, Type: {type(temperature)}")

# Scientific notation
scientific = 2.5e3  # 2.5 * 10^3 = 2500.0
tiny = 1.5e-4       # 1.5 * 10^-4 = 0.00015

print(f"\nScientific notation 2.5e3 = {scientific}")
print(f"Tiny number 1.5e-4 = {tiny}")

# Float precision - Be aware of floating point arithmetic!
result = 0.1 + 0.2
print(f"\n0.1 + 0.2 = {result}")  # Not exactly 0.3!
print(f"Is it equal to 0.3? {result == 0.3}")  # False!

# Use round() for comparison or display
print(f"Rounded: {round(result, 1)}")

# ============================================================================
# SECTION 3: STRING (str)
# ============================================================================
print("\n" + "="*60)
print("STRINGS (str)")
print("="*60)

# Strings are sequences of characters
name = "Alice"
message = 'Hello, World!'
multiline = """This is a
multiline
string"""

print(f"Name: {name}, Type: {type(name)}")
print(f"Message: {message}")
print(f"Multiline:\n{multiline}")

# String operations
greeting = "Hello"
subject = "Python"
combined = greeting + " " + subject  # Concatenation
repeated = "Ha" * 3                   # Repetition

print(f"\nConcatenation: {combined}")
print(f"Repetition: {repeated}")

# String indexing and slicing (0-based indexing)
text = "Python Programming"
print(f"\nOriginal: {text}")
print(f"First character: {text[0]}")
print(f"Last character: {text[-1]}")
print(f"First 6 characters: {text[0:6]}")
print(f"From index 7 onwards: {text[7:]}")
print(f"Last 11 characters: {text[-11:]}")

# Common string methods
sample = "  Hello, Python!  "
print(f"\nOriginal: '{sample}'")
print(f"Upper: {sample.upper()}")
print(f"Lower: {sample.lower()}")
print(f"Strip whitespace: '{sample.strip()}'")
print(f"Replace: {sample.replace('Python', 'World')}")
print(f"Length: {len(sample)}")

# String immutability - strings cannot be changed in place
original = "Hello"
# original[0] = 'h'  # This would cause an error!
modified = 'h' + original[1:]  # Create new string instead
print(f"\nOriginal: {original}")
print(f"Modified: {modified}")

# ============================================================================
# SECTION 4: BOOLEAN (bool)
# ============================================================================
print("\n" + "="*60)
print("BOOLEANS (bool)")
print("="*60)

# Booleans represent True or False (note the capitalization!)
is_valid = True
is_empty = False

print(f"Is valid: {is_valid}, Type: {type(is_valid)}")
print(f"Is empty: {is_empty}, Type: {type(is_empty)}")

# Comparison operations return booleans
print(f"\n5 > 3: {5 > 3}")
print(f"10 == 10: {10 == 10}")
print(f"'a' < 'b': {'a' < 'b'}")

# Boolean operations: and, or, not
x = True
y = False
print(f"\nTrue and False: {x and y}")
print(f"True or False: {x or y}")
print(f"not True: {not x}")

# Truthy and Falsy values
# In Python, many values can be evaluated as True or False
print("\nTruthy and Falsy values:")
print(f"bool(0): {bool(0)}")           # False
print(f"bool(1): {bool(1)}")           # True
print(f"bool(''): {bool('')}")         # False (empty string)
print(f"bool('text'): {bool('text')}") # True (non-empty string)
print(f"bool(None): {bool(None)}")     # False
print(f"bool([]): {bool([])}")         # False (empty list)
print(f"bool([1, 2]): {bool([1, 2])}") # True (non-empty list)

# ============================================================================
# SECTION 5: NONE TYPE (NoneType)
# ============================================================================
print("\n" + "="*60)
print("NONE TYPE (NoneType)")
print("="*60)

# None represents the absence of a value
result = None
print(f"Result: {result}, Type: {type(result)}")

# Used as default value or to indicate "no value"
def get_user_age():
    return None  # Might return None if age is unknown

user_age = get_user_age()
print(f"\nUser age: {user_age}")

# Check for None using 'is' (not ==)
if user_age is None:
    print("Age is not available")

# ============================================================================
# SECTION 6: TYPE CHECKING AND CONVERSION
# ============================================================================
print("\n" + "="*60)
print("TYPE CHECKING AND CONVERSION")
print("="*60)

# Use type() to check the type
value = 42
print(f"Value: {value}, Type: {type(value)}")

# Use isinstance() to check if value is of a certain type
print(f"\nIs 42 an integer? {isinstance(value, int)}")
print(f"Is 42 a float? {isinstance(value, float)}")
print(f"Is 42 a string? {isinstance(value, str)}")

# Type conversion (casting)
print("\nType Conversion Examples:")

# int to float
num_int = 10
num_float = float(num_int)
print(f"int {num_int} to float: {num_float}")

# float to int (truncates decimal part)
price_float = 19.99
price_int = int(price_float)
print(f"float {price_float} to int: {price_int}")

# string to int
age_str = "25"
age_int = int(age_str)
print(f"string '{age_str}' to int: {age_int}")

# int to string
count = 100
count_str = str(count)
print(f"int {count} to string: '{count_str}'")

# string to float
price_str = "19.99"
price = float(price_str)
print(f"string '{price_str}' to float: {price}")

# bool to int (True=1, False=0)
print(f"\nTrue to int: {int(True)}")
print(f"False to int: {int(False)}")

# int to bool (0=False, non-zero=True)
print(f"int(0) to bool: {bool(0)}")
print(f"int(5) to bool: {bool(5)}")

# Invalid conversions will raise errors
try:
    invalid = int("hello")  # This will fail!
except ValueError as e:
    print(f"\nError converting 'hello' to int: {e}")

# ============================================================================
# SECTION 7: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: User input and type conversion
print("\n1. Processing User Input:")
user_input = "28"  # Simulating input from user
user_age = int(user_input)  # Convert to int
print(f"User entered: '{user_input}' (type: {type(user_input).__name__})")
print(f"Converted to: {user_age} (type: {type(user_age).__name__})")

# Example 2: Mixing types in calculations
print("\n2. Mixed Type Calculations:")
quantity = 5        # int
price = 12.99       # float
total = quantity * price  # Result is float
print(f"{quantity} items × ${price} = ${total}")
print(f"Result type: {type(total).__name__}")

# Example 3: String formatting with different types
print("\n3. String Formatting:")
name = "Bob"
age = 30
height = 5.9
is_student = False

# Using f-strings (modern way)
profile = f"Name: {name}, Age: {age}, Height: {height}ft, Student: {is_student}"
print(profile)

# Using format() method
profile2 = "Name: {}, Age: {}, Height: {}ft".format(name, age, height)
print(profile2)

# Example 4: Type checking before operations
print("\n4. Safe Type Operations:")
def safe_divide(a, b):
    """Safely divide two numbers after type checking"""
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return "Error: Both inputs must be numbers"
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

print(f"10 / 2 = {safe_divide(10, 2)}")
print(f"10 / 0 = {safe_divide(10, 0)}")
print(f"10 / 'a' = {safe_divide(10, 'a')}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("""
1. Python has 5 basic built-in types: int, float, str, bool, None
2. Use type() to check types, isinstance() for type validation
3. Convert between types using int(), float(), str(), bool()
4. Be aware of float precision issues in calculations
5. Strings are immutable - you create new strings, not modify them
6. Everything in Python can be evaluated as True or False (truthy/falsy)
7. Use 'is' to compare with None, not '=='
8. Invalid type conversions raise ValueError exceptions
""")
