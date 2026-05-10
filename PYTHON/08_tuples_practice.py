"""
PRACTICE CHALLENGE: TUPLES
===========================

TASK: Work with Immutable Data Structures

Practice using tuples for various scenarios.

REQUIREMENTS:
-------------

Part 1: Tuple Basics
- Create tuple with 5 different colors
- Access and print first, middle, and last elements
- Try to change an element (show it fails)
- Create new tuple with one color changed
- Concatenate two color tuples
- Print length of combined tuple

Part 2: Tuple Unpacking
Given: data = ("Alice", 25, "Engineer", "New York", 75000)
- Unpack into: name, age, job, city, salary
- Print each variable
- Swap two variables using tuple unpacking
- Unpack first, last, and rest using *
- Create function that returns 3 values, unpack them

Part 3: Coordinate System
- Create tuples for 5 points: (x, y)
- Write function to calculate distance between two points
- Find furthest pair of points
- Find closest pair of points
- Calculate centroid (average x, average y) of all points

Part 4: Database Records
Create employee database as tuple of tuples:
(employee_id, name, department, salary)
- At least 7 employees
- 3 departments
- Find highest paid employee
- Calculate average salary by department
- List all employees in "Engineering"

Part 5: Tuple Methods
Given: numbers = (1, 2, 3, 2, 4, 2, 5, 2, 6, 2)
- Count occurrences of 2
- Find index of first 5
- Try to use a list method (show it fails)
- Convert to list, modify, convert back to tuple
- Compare tuple vs list size using sys.getsizeof()

Part 6: RGB Color Mixer
- Define tuples for primary colors: RED, GREEN, BLUE
- Create function mix_two_colors(c1, c2)
- Create function lighten(color, amount)
- Create function darken(color, amount)
- Mix RED and BLUE to get PURPLE
- Create a rainbow list of tuples

Part 7: Named Tuples
Use namedtuple for:
- Student: name, age, grade, gpa
- Book: title, author, year, isbn
- Create 5 students
- Create 5 books
- Sort students by GPA
- Sort books by year
- Access fields by name and by index

Part 8: Tuple as Dictionary Keys
Create grade book:
- Key: (student_name, subject)
- Value: grade
Example: ("Alice", "Math"): 95
- Add 10 entries (3 students, 3-4 subjects each)
- Calculate average grade per student
- Calculate average grade per subject
- Find subject with highest average

Part 9: Return Multiple Values
Create functions that return tuples:
- get_rectangle_properties(length, width): 
    returns (area, perimeter)
- get_circle_properties(radius): 
    returns (area, circumference, diameter)
- analyze_numbers(list): 
    returns (min, max, sum, average, count)
Test each function and unpack results

Part 10: Immutability Challenge
Given: data = ([1, 2, 3], "hello", 42)
- Show tuple itself can't be changed
- Show list inside CAN be modified
- Explain when this might cause problems
- Create deep copy that prevents inner changes
- Compare with fully immutable version

BONUS CHALLENGES:
-----------------

Bonus 1: Frequency Counter
Given: items = (1, 2, 2, 3, 3, 3, 4, 4, 4, 4)
Create frequency dictionary:
{1: 1, 2: 2, 3: 3, 4: 4}

Bonus 2: Nested Tuple Processing
Given matrix as tuple of tuples:
matrix = (
    (1, 2, 3, 4),
    (5, 6, 7, 8),
    (9, 10, 11, 12)
)
- Sum all elements
- Find element positions (row, col) of value
- Transpose the matrix

Bonus 3: Tuple Sorting
Given: students = [
    ("Alice", 25, 3.8),
    ("Bob", 22, 3.5),
    ("Charlie", 23, 3.9),
    ("Diana", 24, 3.7)
]
Sort by:
- Name (alphabetically)
- Age (youngest first)
- GPA (highest first)

HINTS:
------
1. Tuples are immutable - create new ones instead of modifying
2. Use tuple unpacking for elegant code
3. Tuples can contain mutable objects
4. Good for returning multiple values
5. Use as dict keys when you need composite keys
"""

# YOUR CODE HERE

# Part 1: Tuple Basics
print("="*60)
print("PART 1: TUPLE BASICS")
print("="*60)

# TODO: Implement tuple basics

# Continue with remaining parts...
