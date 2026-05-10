"""
CONCEPT 4: CONTROL FLOW - IF/ELIF/ELSE STATEMENTS
==================================================

Control flow allows your program to make decisions and execute different
code based on conditions. This is fundamental to creating dynamic programs
that respond to different situations.

KEY POINTS TO REMEMBER:
-----------------------
1. if statements execute code only when a condition is True
2. elif (else if) allows checking multiple conditions in sequence
3. else catches all cases not handled by if/elif
4. Indentation defines which code belongs to each branch
5. Conditions can be combined using 'and', 'or', 'not'
6. Comparison operators: ==, !=, <, >, <=, >=
7. Membership operators: in, not in
8. Identity operators: is, is not
"""

# ============================================================================
# SECTION 1: BASIC IF STATEMENT
# ============================================================================
print("="*60)
print("BASIC IF STATEMENTS")
print("="*60)

# Simple if statement
age = 20
if age >= 18:
    print(f"Age {age}: You are an adult")
    print("You can vote!")

# If condition is False, the indented block is skipped
age = 15
if age >= 18:
    print("This won't print because age < 18")

print("This always prints (not indented under if)\n")

# ============================================================================
# SECTION 2: IF-ELSE STATEMENTS
# ============================================================================
print("="*60)
print("IF-ELSE STATEMENTS")
print("="*60)

# Two-way branching
temperature = 25
if temperature > 30:
    print("It's hot outside!")
else:
    print("It's not too hot")

# Another example
score = 85
if score >= 60:
    print(f"Score {score}: PASS")
else:
    print(f"Score {score}: FAIL")

# ============================================================================
# SECTION 3: IF-ELIF-ELSE STATEMENTS
# ============================================================================
print("\n" + "="*60)
print("IF-ELIF-ELSE STATEMENTS")
print("="*60)

# Multiple conditions checked in order
grade = 87

if grade >= 90:
    letter = "A"
elif grade >= 80:
    letter = "B"
elif grade >= 70:
    letter = "C"
elif grade >= 60:
    letter = "D"
else:
    letter = "F"

print(f"Score {grade} = Grade {letter}")

# Order matters! First True condition wins
number = 75
if number > 50:
    print("Number is greater than 50")  # This executes
elif number > 60:
    print("This won't execute even though it's true!")
elif number > 70:
    print("This won't execute either!")

# ============================================================================
# SECTION 4: COMPARISON OPERATORS
# ============================================================================
print("\n" + "="*60)
print("COMPARISON OPERATORS")
print("="*60)

x = 10
y = 20

print(f"x = {x}, y = {y}")
print(f"x == y: {x == y}")   # Equal to
print(f"x != y: {x != y}")   # Not equal to
print(f"x < y: {x < y}")     # Less than
print(f"x > y: {x > y}")     # Greater than
print(f"x <= y: {x <= y}")   # Less than or equal
print(f"x >= y: {x >= y}")   # Greater than or equal

# Chaining comparisons (Python feature!)
age = 25
if 18 <= age < 65:
    print(f"\nAge {age} is in the working age range")

# ============================================================================
# SECTION 5: LOGICAL OPERATORS (AND, OR, NOT)
# ============================================================================
print("\n" + "="*60)
print("LOGICAL OPERATORS")
print("="*60)

# AND - Both conditions must be True
age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive!")

# OR - At least one condition must be True
is_weekend = False
is_holiday = True

if is_weekend or is_holiday:
    print("No work today!")

# NOT - Reverses the boolean value
is_raining = False
if not is_raining:
    print("You don't need an umbrella")

# Combining multiple operators
temperature = 28
is_sunny = True
has_sunscreen = False

if temperature > 25 and is_sunny and not has_sunscreen:
    print("It's hot and sunny - you should get sunscreen!")

# ============================================================================
# SECTION 6: MEMBERSHIP OPERATORS (IN, NOT IN)
# ============================================================================
print("\n" + "="*60)
print("MEMBERSHIP OPERATORS")
print("="*60)

# Check if value exists in a sequence
fruits = ["apple", "banana", "orange"]

if "apple" in fruits:
    print("We have apples!")

if "grape" not in fruits:
    print("We don't have grapes")

# Works with strings too
message = "Hello, World!"
if "Hello" in message:
    print("Message contains 'Hello'")

# ============================================================================
# SECTION 7: IDENTITY OPERATORS (IS, IS NOT)
# ============================================================================
print("\n" + "="*60)
print("IDENTITY OPERATORS")
print("="*60)

# 'is' checks if two variables refer to the SAME object in memory
# '==' checks if two variables have the SAME value

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a == b: {a == b}")  # True (same values)
print(f"a is b: {a is b}")  # False (different objects)
print(f"a is c: {a is c}")  # True (same object)

# Common use: checking for None
value = None
if value is None:
    print("Value is None")

# ============================================================================
# SECTION 8: NESTED IF STATEMENTS
# ============================================================================
print("\n" + "="*60)
print("NESTED IF STATEMENTS")
print("="*60)

# If statements inside other if statements
age = 25
has_ticket = True
has_id = True

if age >= 18:
    print("Age requirement met")
    if has_ticket:
        print("Ticket verified")
        if has_id:
            print("Welcome to the concert!")
        else:
            print("ID required for entry")
    else:
        print("Please purchase a ticket")
else:
    print("Must be 18 or older")

# ============================================================================
# SECTION 9: TERNARY OPERATOR (CONDITIONAL EXPRESSION)
# ============================================================================
print("\n" + "="*60)
print("TERNARY OPERATOR (SHORTHAND)")
print("="*60)

# Shorthand for simple if-else
age = 20
status = "Adult" if age >= 18 else "Minor"
print(f"Age {age}: {status}")

# Equivalent to:
# if age >= 18:
#     status = "Adult"
# else:
#     status = "Minor"

# Another example
score = 75
result = "Pass" if score >= 60 else "Fail"
print(f"Score {score}: {result}")

# ============================================================================
# SECTION 10: TRUTHY AND FALSY VALUES
# ============================================================================
print("\n" + "="*60)
print("TRUTHY AND FALSY VALUES")
print("="*60)

# In Python, many values evaluate to True or False in boolean context
# FALSY values: False, None, 0, 0.0, '', [], {}, ()
# Everything else is TRUTHY

# Empty string is falsy
name = ""
if name:
    print("Name is provided")
else:
    print("Name is empty (falsy)")

# Non-empty string is truthy
name = "Alice"
if name:
    print(f"Hello, {name}!")

# Zero is falsy
count = 0
if count:
    print("Count is non-zero")
else:
    print("Count is zero (falsy)")

# Empty list is falsy
items = []
if items:
    print("List has items")
else:
    print("List is empty (falsy)")

# ============================================================================
# SECTION 11: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Login validation
username = "admin"
password = "pass123"

if username == "admin" and password == "pass123":
    print("✓ Login successful")
else:
    print("✗ Invalid credentials")

# Example 2: Discount calculator
purchase_amount = 150
is_member = True

if is_member:
    if purchase_amount >= 100:
        discount = 0.20  # 20% discount
    else:
        discount = 0.10  # 10% discount
else:
    if purchase_amount >= 100:
        discount = 0.05  # 5% discount
    else:
        discount = 0  # No discount

final_price = purchase_amount * (1 - discount)
print(f"\nPurchase: ${purchase_amount}")
print(f"Member: {is_member}")
print(f"Discount: {discount * 100}%")
print(f"Final price: ${final_price:.2f}")

# Example 3: BMI calculator with categories
weight = 70  # kg
height = 1.75  # meters
bmi = weight / (height ** 2)

print(f"\nWeight: {weight}kg, Height: {height}m")
print(f"BMI: {bmi:.1f}")

if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal weight"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

print(f"Category: {category}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Indentation defines code blocks")
print("2. Conditions are evaluated top to bottom")
print("3. First True condition wins in if-elif chain")
print("4. Use 'and' for all conditions True, 'or' for any True")
print("5. 'is' checks identity, '==' checks value equality")
print("6. Many values have truthy/falsy behavior")
print("="*60)
