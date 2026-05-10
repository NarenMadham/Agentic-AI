# github-copilot-disable
"""
PRACTICE CHALLENGE - Concept 1: Python Syntax and Semantics

YOUR TASK:
Create a simple program that demonstrates your understanding of Python syntax.

Requirements:
1. Create a function called 'student_info' that takes three parameters:
   - name (string)
   - age (integer)
   - grade (float)

2. Inside the function:
   - Use proper indentation (4 spaces)
   - Add a docstring explaining what the function does
   - Print a formatted message showing all three pieces of information
   - Calculate and print the year they were born (use 2026 as current year)
   - Return a dictionary with keys: 'name', 'age', 'grade', 'birth_year'

3. After defining the function:
   - Call it with your own information (or make up data)
   - Store the returned dictionary in a variable
   - Print the dictionary

4. Demonstrate dynamic typing:
   - Create a variable called 'data' and assign it an integer value
   - Print the value and its type
   - Reassign 'data' to a string
   - Print the value and its type again

BONUS CHALLENGE:
- Add comments explaining each section of your code
- Use f-strings for all your formatted output
- Follow PEP 8 naming conventions

Your code starts below this line:
"""

# Write your solution here:

func student_info(name, age, grade):
    """
        This function takes a student's name, age, and grade, prints the information,
    """
    print(f"Name: {name}, Age: {age}, Grade: {grade}")
    birthYear = 2026 - age
    return {
        "Name": name, 
        "Age": age,
        "Grade": grade,
        "Birth Year": birthYear
    }


res = student_info("Naren", 28, "A")
print("Student Info: ", res)

data = 108
print(data)
print(type(data))

data = "Naren"
print(data)
print(type(data))

