"""
PRACTICE CHALLENGE: FUNCTIONS
==============================

TASK: Create a "Utility Functions Library"

You will write various utility functions to practice:
1. Function definition and parameters
2. Return values
3. Default parameters
4. *args and **kwargs
5. Lambda functions
6. Recursion

REQUIREMENTS:
-------------

Part 1: Basic Calculator Functions
Create functions for:
- add(a, b): Return sum
- subtract(a, b): Return difference
- multiply(a, b): Return product
- divide(a, b): Return quotient (handle division by zero!)
- calculator(operation, a, b): Perform operation based on string
  * "add", "subtract", "multiply", "divide"
  * Return result or error message
Test all functions

Part 2: String Functions
Create functions for:
- count_vowels(text): Return number of vowels
- reverse_string(text): Return reversed string
- is_palindrome(text): Return True/False
- title_case(text): Convert "hello world" to "Hello World"
- count_words(text): Return word count
Test with various strings

Part 3: List Functions
Create functions for:
- find_max(numbers): Return maximum value
- find_min(numbers): Return minimum value
- average(numbers): Return average (handle empty list)
- remove_duplicates(items): Return list without duplicates
- merge_sorted(list1, list2): Merge two sorted lists into one sorted list
Test with various lists

Part 4: Functions with Default Parameters
Create:
- greet(name, greeting="Hello", punctuation="!"): 
    Return formatted greeting
- power(base, exponent=2): 
    Return base raised to exponent
- format_price(amount, currency="$", decimals=2): 
    Return formatted price string
Test with and without providing optional parameters

Part 5: Variable Arguments (*args)
Create:
- sum_all(*numbers): Return sum of all arguments
- multiply_all(*numbers): Return product of all arguments
- concat_strings(*strings, separator=" "): 
    Join all strings with separator
- find_maximum(*numbers): Return largest number
Test with different numbers of arguments

Part 6: Keyword Arguments (**kwargs)
Create:
- build_profile(**info): 
    Create and return formatted profile string
- create_database_query(**conditions): 
    Build SQL-like WHERE clause
- send_email(to, subject, **options):
    Print email details including optional cc, bcc, priority
Test with various keyword arguments

Part 7: Lambda Functions
Create lambda functions for:
- cube: x cubed
- is_even: returns True if number is even
- full_name: combines first and last name
Use these with:
- map() to apply to a list
- filter() to filter a list
- sorted() with custom key

Part 8: Recursive Functions
Create:
- factorial(n): Calculate factorial recursively
- fibonacci(n): Return nth Fibonacci number
- sum_digits(n): Sum digits of number (e.g., 123 -> 6)
- countdown(n): Print countdown from n to 1
Test each recursive function

Part 9: Function Composition
Create:
- apply_discount(price, discount_percent): Return discounted price
- apply_tax(price, tax_percent): Return price with tax
- calculate_final_price(price, discount, tax):
    Apply discount, then tax, return final price
    Use the two functions above
Test with various values

Part 10: Higher-Order Functions
Create:
- apply_operation(numbers, operation):
    Apply operation function to each number in list
- filter_by_condition(items, condition):
    Filter items where condition(item) is True
- transform_values(dictionary, transformer):
    Apply transformer function to all dictionary values

Example usage:
  apply_operation([1,2,3], lambda x: x*2) -> [2,4,6]
  filter_by_condition([1,2,3,4], lambda x: x%2==0) -> [2,4]

BONUS CHALLENGES:
-----------------

Bonus 1: Prime Number Functions
Create:
- is_prime(n): Return True if n is prime
- get_primes(limit): Return list of all primes up to limit
- prime_factors(n): Return list of prime factors

Bonus 2: Decorator Pattern (Advanced)
Create a function decorator:
- timing_decorator(func): Measures and prints execution time
- Apply it to a slow function

Bonus 3: Memoization (Advanced)
Create:
- memoized_fibonacci(n): Fibonacci with caching for efficiency
- Compare with regular recursive version for n=35

HINTS:
------
1. Use descriptive function names
2. Add docstrings to document your functions
3. Handle edge cases (empty lists, zero division, etc.)
4. Test each function with multiple inputs
5. Use type hints if you want (def func(x: int) -> int:)
"""

# YOUR CODE HERE

# Part 1: Basic Calculator Functions
print("="*60)
print("PART 1: BASIC CALCULATOR FUNCTIONS")
print("="*60)

# TODO: Implement calculator functions

# Part 2: String Functions
print("\n" + "="*60)
print("PART 2: STRING FUNCTIONS")
print("="*60)

# TODO: Implement string functions

# Continue with remaining parts...
