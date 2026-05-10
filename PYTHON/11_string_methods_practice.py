"""
PRACTICE CHALLENGE: STRING METHODS
===================================

TASK: Master String Manipulation

Practice using string methods for various text processing tasks.

REQUIREMENTS:
-------------

Part 1: Case Conversion
Given: text = "the quick BROWN fox JUMPS over THE lazy DOG"
- Convert to all uppercase
- Convert to all lowercase
- Convert to title case
- Capitalize first letter only
- Swap case

Part 2: String Searching
Given: text = "Python is amazing and Python is powerful and Python is popular"
- Count occurrences of "Python"
- Find index of first "amazing"
- Find index of last "Python"
- Check if starts with "Python"
- Check if ends with "popular"
- Check if "powerful" is in text

Part 3: String Cleaning
Given: text = "   Hello,    World!   Extra   Spaces   "
- Remove leading and trailing whitespace
- Replace multiple spaces with single space
- Remove all whitespace
- Remove commas and exclamation marks
- Clean to: "Hello World Extra Spaces"

Part 4: String Splitting and Joining
Given: csv = "apple,banana,orange,grape,mango"
Given: sentence = "The quick brown fox jumps"
- Split CSV into list
- Split sentence into words
- Join fruits with " | "
- Join words with "-"
- Reverse word order in sentence

Part 5: String Validation
Create validation functions for:
- is_valid_username(s): alphanumeric, 3-20 chars
- is_valid_password(s): at least 8 chars, has digit, has letter
- is_valid_email(s): contains @ and .
- is_phone_number(s): exactly 10 digits
Test each with valid and invalid inputs

Part 6: String Formatting
Create formatted strings for:
- Name: "Alice", Age: 25, City: "New York"
  Output: "Alice (25) from New York"
- Price: 19.99
  Output: "Price: $19.99"
- Number: 1234567
  Output: "Number: 1,234,567"
- Percentage: 0.856
  Output: "86% complete"

Part 7: Text Processing
Given paragraph: "Python is a high-level programming language. Python is easy to learn. Python is widely used."
- Count total words
- Count unique words
- Find longest word
- Count sentences (split by .)
- Replace "Python" with "JavaScript"
- Extract all words starting with 'l'

Part 8: String Transformations
Given: "hello world"
- Reverse the entire string
- Reverse each word
- Capitalize first letter of each word
- Convert to "snake_case"
- Convert to "camelCase"
- Remove vowels

Part 9: Data Extraction
Given: "Order #12345, Total: $99.99, Date: 2024-01-15"
Extract:
- Order number (12345)
- Total amount (99.99)
- Date (2024-01-15)
Create function extract_order_info(text) that returns dict

Part 10: Real-World Application - Log Parser
Given log entries:
"[ERROR] 2024-01-15 10:30:00 - Database connection failed"
"[INFO] 2024-01-15 10:31:00 - System started successfully"
"[WARNING] 2024-01-15 10:32:00 - High memory usage detected"

Create function parse_log(entry) that returns:
{
    'level': 'ERROR',
    'timestamp': '2024-01-15 10:30:00',
    'message': 'Database connection failed'
}

BONUS CHALLENGES:
-----------------

Bonus 1: Word Wrap
Create function wrap_text(text, width) that wraps text at word boundaries:
Input: "The quick brown fox jumps over the lazy dog", width=20
Output:
"The quick brown fox
jumps over the lazy
dog"

Bonus 2: Acronym Generator
Create function make_acronym(phrase):
"Portable Network Graphics" -> "PNG"
"Hypertext Markup Language" -> "HTML"

Bonus 3: Caesar Cipher
Implement encrypt(text, shift) and decrypt(text, shift):
encrypt("HELLO", 3) -> "KHOOR"
decrypt("KHOOR", 3) -> "HELLO"

HINTS:
------
1. Chain string methods for complex transformations
2. Use split() and join() together often
3. List comprehensions work great with strings
4. Remember strings are immutable
5. Use strip() to clean input data
"""

# YOUR CODE HERE

# Part 1: Case Conversion
print("="*60)
print("PART 1: CASE CONVERSION")
print("="*60)

# TODO: Implement case conversion

# Continue with remaining parts...
