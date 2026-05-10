"""
PRACTICE CHALLENGE: LIST COMPREHENSIONS & GENERATORS
=====================================================

TASK: Master Comprehensions and Generators

Practice creating efficient, Pythonic code with comprehensions and generators.

REQUIREMENTS:
-------------

Part 1: Basic List Comprehensions
Create list comprehensions for:
- Cubes of numbers 1-10
- Numbers divisible by 7 from 1-100
- First letter of each word in a sentence (capitalized)
- Lengths of words in a list
- Absolute values of [-5, -3, -1, 0, 1, 3, 5]

Part 2: Conditional Comprehensions
Given: numbers = range(1, 51)
Create comprehensions for:
- Even numbers only
- Numbers divisible by both 3 and 5
- "Fizz" if divisible by 3, "Buzz" if by 5, "FizzBuzz" if both, else number
- Positive numbers from mixed list
- Words longer than 4 characters

Part 3: Dictionary Comprehensions
Create:
- {number: square} for 1-10
- {word: len(word)} for list of words
- Invert a dictionary (swap keys and values)
- Filter dictionary to keep values > threshold
- Convert list of tuples to dictionary

Part 4: Set Comprehensions
Create:
- Set of unique remainders when dividing 1-100 by 7
- Set of unique word lengths
- Set of characters in a string (no spaces)
- Set of squares that are also cubes (1-1000)

Part 5: Nested Comprehensions
Create:
- Multiplication table (10x10) as 2D list
- Flatten a 2D list
- All pairs (x, y) where x < y from range(5)
- Chess board positions (a1-h8)
- Matrix transpose

Part 6: Generator Expressions
Create generators for:
- Squares of numbers (don't convert to list yet)
- Lines in a file (memory efficient)
- Fibonacci numbers (infinite)
- Prime numbers
- Random numbers (infinite)
Compare memory usage with list comprehension

Part 7: Generator Functions
Implement:
- count_up(start, stop): Yield numbers from start to stop
- read_large_file(filename): Yield lines one by one
- chunk_data(data, size): Yield chunks of specified size
- filter_data(data, condition): Yield filtered items
- running_average(numbers): Yield running average

Part 8: Infinite Generators
Create:
- infinite_counter(): Count from 0 indefinitely
- cycle(iterable): Cycle through iterable infinitely
- repeat(value, times): Repeat value n times or infinitely
- alternating(): Yield 1, -1, 1, -1, ...
Test each safely with next() or limited iteration

Part 9: Performance Comparison
Compare performance and memory:
- List comp vs generator for summing 1,000,000 numbers
- List comp vs generator for filtering large dataset
- Nested loops vs nested comprehension
- Measure time and memory for each
- Document findings

Part 10: Real-World Applications
Implement:
- CSV parser with comprehensions
- Log file analyzer (generator-based)
- Data pipeline (multiple generators chained)
- Lazy data loader for large dataset
- Stream processor (process data as it arrives)

BONUS CHALLENGES:
-----------------

Bonus 1: Comprehension Golf
Solve in one line each:
- Flatten [[1,2], [3,4], [5,6]] 
- Sum of squares of even numbers 1-100
- Dictionary of {char: count} for string
- Remove vowels from string
- Palindrome checker using comprehension

Bonus 2: Advanced Generators
Create:
- merge_sorted(*iterables): Merge sorted iterables
- sliding_window(iterable, n): Yield n-item windows
- throttle(iterable, delay): Yield items with delay
- deduplicate(iterable): Yield unique consecutive items

Bonus 3: Generator Pipeline
Build data processing pipeline:
- Read large CSV
- Filter rows by condition
- Transform data
- Aggregate results
- All using chained generators (memory efficient)

HINTS:
------
1. Comprehensions: [expr for item in iterable if condition]
2. Generators save memory - use for large data
3. Use next() to get single value from generator
4. yield makes a function a generator
5. Generator expressions use ()
6. Can chain multiple comprehensions
"""

# YOUR CODE HERE

# Part 1: Basic List Comprehensions
print("="*60)
print("PART 1: BASIC LIST COMPREHENSIONS")
print("="*60)

# TODO: Create various list comprehensions

# Part 2: Conditional Comprehensions
print("\n" + "="*60)
print("PART 2: CONDITIONAL COMPREHENSIONS")
print("="*60)

# TODO: Implement conditional comprehensions

# Continue with remaining parts...
