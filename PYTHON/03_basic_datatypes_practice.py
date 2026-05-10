"""
PRACTICE CHALLENGE: BASIC DATATYPES IN PYTHON
==============================================

TASK: Create a "Personal Information Processor"

You will write a program that:
1. Stores different types of personal information
2. Performs type conversions and validations
3. Calculates and formats output based on the data

REQUIREMENTS:
-------------

Part 1: Variable Declaration and Type Display
- Create variables for: name (str), age (int), height in meters (float), 
  is_employed (bool), middle_name (None if not applicable)
- Print each variable with its value and type

Part 2: Type Conversions
- Convert age to string and concatenate with " years old"
- Convert height to string with 2 decimal places
- Convert is_employed to an integer (1 or 0)
- Try to convert a non-numeric string to int and handle any error

Part 3: String Manipulation
- Create a full_name by combining first name and a last name
- Convert the name to uppercase and lowercase
- Extract and print the first 3 characters of the name
- Count and print the length of the full name

Part 4: Boolean Operations
- Check if age is greater than 18 (adult check)
- Check if age is between 13 and 19 (teenager check)
- Combine: is adult AND is employed
- Print results with descriptive messages

Part 5: Calculations with Mixed Types
- Calculate birth year (current year is 2024)
- Calculate BMI if weight is 70kg using: BMI = weight / (height^2)
- Format and display the result with 1 decimal place

Part 6: Type Checking and Validation
- Create a function called 'validate_age' that:
  * Takes an input value
  * Checks if it's an integer
  * Checks if it's in valid range (0-150)
  * Returns True/False with a message
- Test it with: 25, "25", 200, -5

STARTER CODE:
-------------
Fill in the sections below with your solution.
"""

# Part 1: Variable Declaration and Type Display
print("="*60)
print("PART 1: VARIABLE DECLARATION")
print("="*60)

# TODO: Create variables for personal information
# name = 
# age = 
# height = 
# is_employed = 
# middle_name = 

# TODO: Print each variable with its type


# Part 2: Type Conversions
print("\n" + "="*60)
print("PART 2: TYPE CONVERSIONS")
print("="*60)

# TODO: Convert age to string and concatenate


# TODO: Convert height to string with 2 decimal places


# TODO: Convert is_employed to integer


# TODO: Try converting "abc123" to int and handle error


# Part 3: String Manipulation
print("\n" + "="*60)
print("PART 3: STRING MANIPULATION")
print("="*60)

# TODO: Create full_name by combining first and last name


# TODO: Convert to uppercase and lowercase


# TODO: Extract first 3 characters


# TODO: Print length of full name


# Part 4: Boolean Operations
print("\n" + "="*60)
print("PART 4: BOOLEAN OPERATIONS")
print("="*60)

# TODO: Check if adult (age > 18)


# TODO: Check if teenager (13 <= age <= 19)


# TODO: Check if adult AND employed


# Part 5: Calculations with Mixed Types
print("\n" + "="*60)
print("PART 5: CALCULATIONS")
print("="*60)

# TODO: Calculate birth year (2024 - age)


# TODO: Calculate BMI (weight=70kg, BMI = weight / height^2)


# Part 6: Type Checking and Validation
print("\n" + "="*60)
print("PART 6: TYPE CHECKING AND VALIDATION")
print("="*60)

# TODO: Create validate_age function
def validate_age(value):
    """
    Validates if a value is a valid age
    Returns: (bool, str) - (is_valid, message)
    """
    # Your code here
    pass

# TODO: Test the function with different inputs
# Test with: 25, "25", 200, -5


print("\n" + "="*60)
print("CHALLENGE COMPLETE!")
print("="*60)
