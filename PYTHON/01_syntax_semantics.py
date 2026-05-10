"""
Concept 1: Python Basics - Syntax and Semantics

Syntax = The RULES of how to write valid Python code (grammar)
Semantics = The MEANING of what the code does (interpretation)

Key Points for Python Syntax:
1. Python is case-sensitive (Name != name)
2. Indentation matters - it defines code blocks (not curly braces!)
3. Statements end with a newline (no semicolons needed)
4. Comments start with # (single line) or triple quotes for multi-line
5. Python is dynamically typed - no need to declare variable types
"""

# ============================================
# 1. INDENTATION - Python's Way of Defining Blocks
# ============================================

# Correct indentation (4 spaces is standard)
def greet(name):
    print(f"Hello, {name}!")
    print("Welcome to Python!")

greet("Learner")

# The indentation tells Python which statements belong to the function
# Try removing indentation - Python will throw an IndentationError!


# ============================================
# 2. CASE SENSITIVITY
# ============================================

message = "Python is case-sensitive"
Message = "This is a different variable"

print(message)
print(Message)

# These are TWO different variables!


# ============================================
# 3. COMMENTS - Documenting Your Code
# ============================================

# This is a single-line comment

"""
This is a multi-line comment (docstring).
It can span multiple lines.
Often used for function/module documentation.
"""

x = 42  # Inline comment - code runs, comment is ignored


# ============================================
# 4. DYNAMIC TYPING - Variables Can Change Types
# ============================================

value = 10           # value is an integer
print(f"value = {value}, type = {type(value)}")

value = "Now a string"  # Same variable, different type!
print(f"value = {value}, type = {type(value)}")

value = 3.14         # Now it's a float
print(f"value = {value}, type = {type(value)}")


# ============================================
# 5. STATEMENTS AND EXPRESSIONS
# ============================================

# Statement - performs an action
print("This is a statement")

# Expression - evaluates to a value
result = 5 + 3 * 2  # Expression on the right
print(f"Result of expression: {result}")


# ============================================
# 6. MULTIPLE STATEMENTS (when you REALLY need them on one line)
# ============================================

# Generally avoid, but you CAN use semicolons to separate statements
a = 1; b = 2; c = 3
print(f"a={a}, b={b}, c={c}")

# But THIS is more Pythonic (separate lines):
x = 10
y = 20
z = 30
print(f"x={x}, y={y}, z={z}")


# ============================================
# 7. LINE CONTINUATION
# ============================================

# For long lines, use backslash or parentheses
total = 1 + 2 + 3 + \
        4 + 5 + 6

print(f"Total with backslash: {total}")

# Preferred method - implicit continuation with parentheses
total_sum = (1 + 2 + 3 +
             4 + 5 + 6)

print(f"Total with parentheses: {total_sum}")


# ============================================
# 8. BEST PRACTICE EXAMPLE - PEP 8 Style
# ============================================

def calculate_average(numbers):
    """
    Calculate the average of a list of numbers.
    
    Args:
        numbers: List of numeric values
        
    Returns:
        The average as a float
    """
    if len(numbers) == 0:
        return 0
    
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    
    return average


# Test the function
scores = [85, 90, 78, 92, 88]
avg = calculate_average(scores)
print(f"\nTest scores: {scores}")
print(f"Average score: {avg:.2f}")

print("\n" + "="*50)
print("Concept 1 Complete! Review the output above.")
print("="*50)
