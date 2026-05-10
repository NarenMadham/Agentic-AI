# github-copilot-disable
"""
ANNOTATED VERSION - Shows all errors and how to fix them

Below is your code with inline comments showing:
❌ = ERROR (what's wrong)
✅ = FIX (what it should be)
"""

# Write your solution here:

# ❌ ERROR #1: 'func' is NOT a valid Python keyword for defining functions
# ✅ FIX: Use 'def' (short for "define")
func student_info(name, age, grade):
# Should be: def student_info(name, age, grade):

    # ❌ ERROR #2: Incomplete docstring - should describe ALL function behavior
    # ✅ FIX: Add full description including calculation and return value
    """
        This function takes a student's name, age, and grade, prints the information,
    """
    # Should be:
    # """
    # Display student information and calculate birth year.
    # 
    # Args:
    #     name (str): Student's name
    #     age (int): Student's age
    #     grade (float): Student's grade
    # 
    # Returns:
    #     dict: Dictionary containing name, age, grade, and birth_year
    # """
    
    print(f"Name: {name}, Age: {age}, Grade: {grade}")
    
    # ❌ ERROR #3: Variable name 'birthYear' uses camelCase
    # ✅ FIX: Python PEP 8 requires snake_case → 'birth_year'
    birthYear = 2026 - age
    # Should be: birth_year = 2026 - age
    
    # Also should add: print(f"Birth Year: {birth_year}")
    
    # ❌ ERROR #4: Dictionary keys should be lowercase snake_case, not Title Case
    # ✅ FIX: Use lowercase: "name", "age", "grade", "birth_year"
    return {
        "Name": name,              # Should be: "name": name,
        "Age": age,                # Should be: "age": age,
        "Grade": grade,            # Should be: "grade": grade,
        "Birth Year": birthYear    # Should be: "birth_year": birth_year
    }


res = student_info("Naren", 28, "A")

# ❌ ERROR #5: Not using f-string (bonus challenge requirement)
# ✅ FIX: Use f-string for formatted output
print("Student Info: ", res)
# Should be: print(f"Student Info: {res}")

# Dynamic typing demonstration
data = 108

# ❌ ERROR #6: Plain print() doesn't show what you're displaying
# ✅ FIX: Use f-strings to label the output
print(data)
print(type(data))
# Should be:
# print(f"Value: {data}")
# print(f"Type: {type(data)}")

data = "Naren"

# ❌ ERROR #7: Same issue - use f-strings for clarity
print(data)
print(type(data))
# Should be:
# print(f"Value: {data}")
# print(f"Type: {type(data)}")


"""
═══════════════════════════════════════════════════════════
                    COMPLETE SUMMARY
═══════════════════════════════════════════════════════════

ALL ERRORS TO FIX:
==================

1. Line 13: 'func' → 'def'
2. Line 14-16: Incomplete docstring → Add full description with Args and Returns
3. Line 21: 'birthYear' → 'birth_year' (camelCase → snake_case)
4. Line 24-27: Dictionary keys in Title Case → lowercase snake_case:
   • "Name" → "name"
   • "Age" → "age"
   • "Grade" → "grade"
   • "Birth Year" → "birth_year"
5. Line 31: String concatenation → f-string: print(f"Student Info: {res}")
6. Lines 34-35: Plain print → f-strings with labels
7. Lines 38-39: Plain print → f-strings with labels

═══════════════════════════════════════════════════════════
                    CORRECTED VERSION
═══════════════════════════════════════════════════════════
"""

# Here's what your CORRECTED code should look like:

def student_info(name, age, grade):
    """
    Display student information and calculate birth year.
    
    Args:
        name (str): Student's name
        age (int): Student's age
        grade (float): Student's grade
    
    Returns:
        dict: Dictionary containing name, age, grade, and birth_year
    """
    # Print formatted student information
    print(f"Name: {name}, Age: {age}, Grade: {grade}")
    
    # Calculate and print birth year
    birth_year = 2026 - age
    print(f"Birth Year: {birth_year}")
    
    # Return dictionary with all information
    return {
        "name": name,
        "age": age,
        "grade": grade,
        "birth_year": birth_year
    }


# Call the function with sample data
res = student_info("Naren", 28, "A")
print(f"Student Info: {res}")

# Demonstrate dynamic typing - integer
data = 108
print(f"Value: {data}")
print(f"Type: {type(data)}")

# Reassign to string - demonstrates dynamic typing
data = "Naren"
print(f"Value: {data}")
print(f"Type: {type(data)}")

"""
═══════════════════════════════════════════════════════════
                    KEY LEARNING POINTS
═══════════════════════════════════════════════════════════

1. ✅ Always use 'def' to define functions in Python (NOT 'func')

2. ✅ Use snake_case for variables and dictionary keys
   • birth_year ✓ (not birthYear ✗)
   • student_info ✓ (not studentInfo ✗)

3. ✅ Use f-strings for ALL formatted output
   • print(f"Value: {variable}") ✓
   • print("Value:", variable) ✗

4. ✅ Write complete docstrings with:
   • Brief description
   • Args section listing parameters
   • Returns section describing return value

5. ✅ Follow PEP 8 style guide for Python code consistency

═══════════════════════════════════════════════════════════
"""
