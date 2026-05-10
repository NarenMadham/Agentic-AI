"""
PRACTICE CHALLENGE: LOOPS
==========================

TASK: Create a "Data Analysis & Pattern Generator"

You will write programs that use loops to:
1. Process and analyze data
2. Generate patterns
3. Solve mathematical problems
4. Validate inputs

REQUIREMENTS:
-------------

Part 1: Number Analysis
- Given a list: [23, 45, 12, 67, 34, 89, 56, 23, 45, 78]
- Using loops, calculate and print:
  * Sum of all numbers
  * Average (mean) value
  * Maximum and minimum values
  * Count of even vs odd numbers
  * Count of numbers > 50

Part 2: String Manipulation
- Given a string: "Hello, World! How are you today?"
- Using loops:
  * Count vowels (a, e, i, o, u)
  * Count consonants
  * Count spaces
  * Create a string with every word reversed
  * Count how many times each vowel appears

Part 3: Pattern Generator
- Use nested loops to print these patterns:

Pattern A (Right Triangle):
*
**
***
****
*****

Pattern B (Pyramid):
    *
   ***
  *****
 *******
*********

Pattern C (Number Triangle):
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5

Pattern D (Multiplication Grid):
1  2  3  4  5
2  4  6  8  10
3  6  9  12 15
4  8  12 16 20
5  10 15 20 25

Part 4: Prime Number Generator
- Print all prime numbers between 1 and 100
- Use nested loops (outer for candidates, inner to check divisibility)
- Use break when you find a divisor
- Count how many primes you found

Part 5: Fibonacci Sequence
- Generate the first 20 Fibonacci numbers
- Print them in a formatted list
- Find and print:
  * Which Fibonacci numbers are even?
  * What is the sum of even Fibonacci numbers in the sequence?

Part 6: Password Validator
- Create a password validation system using while loop
- Requirements for valid password:
  * At least 8 characters long
  * Contains at least one uppercase letter
  * Contains at least one lowercase letter
  * Contains at least one digit
  * Contains at least one special character (!@#$%^&*)
- Test passwords: ["weak", "Password1!", "SHORT!", "alllowercase123!"]
- Print whether each password is valid and which requirements it fails

Part 7: Shopping Cart Calculator
- Items with prices: [("apple", 1.50), ("banana", 0.75), ("orange", 2.00), 
                      ("milk", 3.50), ("bread", 2.25)]
- Quantities: [3, 6, 2, 1, 2]
- Using loops:
  * Calculate total for each item (price * quantity)
  * Calculate grand total
  * Apply 10% discount if total > $20
  * Print itemized receipt

Part 8: Guess the Number (While Loop)
- Simulate a number guessing game
- Secret number is 42
- Simulate guesses: [50, 30, 40, 45, 42]
- For each guess:
  * Print "Too high" if guess > secret
  * Print "Too low" if guess < secret
  * Print "Correct!" and break if guess == secret
- Count number of attempts

Part 9: Data Cleaning
- Given list with duplicates and invalid values:
  [5, -2, 10, 5, 0, -7, 15, 10, 20, -3, 5, 25]
- Using loops:
  * Remove duplicates (keep first occurrence)
  * Remove negative numbers
  * Print cleaned list
  * Print what was removed

Part 10: Nested List Processing
- Given 2D list (list of lists):
  grades = [
      [85, 90, 78],  # Student 1
      [92, 88, 95],  # Student 2
      [78, 85, 80],  # Student 3
      [90, 92, 88]   # Student 4
  ]
- Using nested loops:
  * Calculate average for each student
  * Find highest and lowest grade overall
  * Calculate average for each subject (column)
  * Print a formatted grade report

BONUS CHALLENGES:
-----------------

Bonus 1: Prime Factorization
- Given number: 84
- Find all prime factors
- Print: "84 = 2 × 2 × 3 × 7"

Bonus 2: Diamond Pattern
Print a diamond shape:
    *
   ***
  *****
 *******
*********
 *******
  *****
   ***
    *

Bonus 3: Caesar Cipher
- Encrypt a message using Caesar cipher (shift each letter by 3)
- Message: "Hello World"
- Use loops to process each character
- Print encrypted message

HINTS:
------
1. Use range() for numeric loops
2. Use enumerate() when you need both index and value
3. Initialize accumulators before loops
4. Use break to exit early
5. Use continue to skip iterations
6. Test loop conditions carefully to avoid infinite loops
"""

# YOUR CODE HERE

# Part 1: Number Analysis
print("="*60)
print("PART 1: NUMBER ANALYSIS")
print("="*60)

numbers = [23, 45, 12, 67, 34, 89, 56, 23, 45, 78]
# TODO: Implement number analysis

# Part 2: String Manipulation
print("\n" + "="*60)
print("PART 2: STRING MANIPULATION")
print("="*60)

text = "Hello, World! How are you today?"
# TODO: Implement string analysis

# Continue with remaining parts...
