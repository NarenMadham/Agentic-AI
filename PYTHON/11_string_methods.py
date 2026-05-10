"""
CONCEPT 11: STRING METHODS
===========================

Strings in Python are powerful and come with many built-in methods for
manipulation, searching, formatting, and transformation.

KEY POINTS TO REMEMBER:
-----------------------
1. Strings are IMMUTABLE - methods return new strings
2. Many methods for case conversion
3. Methods for searching and replacing
4. Methods for trimming and padding
5. Methods for splitting and joining
6. Methods for validation (is* methods)
7. String formatting with f-strings, format(), and %
8. Regular expressions for advanced pattern matching
"""

# ============================================================================
# SECTION 1: CASE CONVERSION
# ============================================================================
print("="*60)
print("CASE CONVERSION")
print("="*60)

text = "Hello World"

# upper() - convert to uppercase
print(f"upper(): {text.upper()}")

# lower() - convert to lowercase
print(f"lower(): {text.lower()}")

# capitalize() - first character uppercase
print(f"capitalize(): {text.capitalize()}")

# title() - first character of each word uppercase
print(f"title(): {'hello world'.title()}")

# swapcase() - swap case of all characters
print(f"swapcase(): {text.swapcase()}")

# casefold() - aggressive lowercase (for comparisons)
german = "Straße"
print(f"casefold(): {german.casefold()}")  # ss replaces ß

# ============================================================================
# SECTION 2: SEARCHING AND CHECKING
# ============================================================================
print("\n" + "="*60)
print("SEARCHING AND CHECKING")
print("="*60)

text = "Python is awesome and Python is popular"

# find() - return index of substring (or -1 if not found)
print(f"find('Python'): {text.find('Python')}")
print(f"find('Java'): {text.find('Java')}")

# rfind() - find from right
print(f"rfind('Python'): {text.rfind('Python')}")

# index() - like find() but raises ValueError if not found
print(f"index('awesome'): {text.index('awesome')}")
# print(text.index('Java'))  # Would raise ValueError!

# count() - count occurrences
print(f"count('Python'): {text.count('Python')}")
print(f"count('is'): {text.count('is')}")

# startswith() and endswith()
print(f"startswith('Python'): {text.startswith('Python')}")
print(f"endswith('popular'): {text.endswith('popular')}")

# in operator - check if substring exists
print(f"'awesome' in text: {'awesome' in text}")

# ============================================================================
# SECTION 3: REPLACING AND REMOVING
# ============================================================================
print("\n" + "="*60)
print("REPLACING AND REMOVING")
print("="*60)

text = "Hello World, Hello Python"

# replace() - replace substring
new_text = text.replace("Hello", "Hi")
print(f"replace('Hello', 'Hi'): {new_text}")

# replace with count
new_text = text.replace("Hello", "Hi", 1)  # Replace only first
print(f"replace (count=1): {new_text}")

# removeprefix() - remove prefix if exists (Python 3.9+)
text = "Hello World"
print(f"removeprefix('Hello '): {text.removeprefix('Hello ')}")

# removesuffix() - remove suffix if exists (Python 3.9+)
print(f"removesuffix(' World'): {text.removesuffix(' World')}")

# ============================================================================
# SECTION 4: TRIMMING AND PADDING
# ============================================================================
print("\n" + "="*60)
print("TRIMMING AND PADDING")
print("="*60)

# strip() - remove whitespace from both ends
text = "   Hello World   "
print(f"Original: '{text}'")
print(f"strip(): '{text.strip()}'")
print(f"lstrip(): '{text.lstrip()}'")  # Left strip
print(f"rstrip(): '{text.rstrip()}'")  # Right strip

# Strip specific characters
text = "***Hello***"
print(f"\nstrip('*'): '{text.strip('*')}'")

# center() - center string with padding
text = "Python"
print(f"\ncenter(20): '{text.center(20)}'")
print(f"center(20, '*'): '{text.center(20, '*')}'")

# ljust() and rjust() - left/right justify
print(f"ljust(15, '-'): '{text.ljust(15, '-')}'")
print(f"rjust(15, '-'): '{text.rjust(15, '-')}'")

# zfill() - pad with zeros
number = "42"
print(f"zfill(5): '{number.zfill(5)}'")

# ============================================================================
# SECTION 5: SPLITTING AND JOINING
# ============================================================================
print("\n" + "="*60)
print("SPLITTING AND JOINING")
print("="*60)

# split() - split string into list
text = "apple,banana,orange,grape"
fruits = text.split(',')
print(f"split(','): {fruits}")

# split() without argument splits on whitespace
text = "one two  three   four"
words = text.split()
print(f"split(): {words}")

# rsplit() - split from right
text = "a-b-c-d-e"
parts = text.rsplit('-', 2)  # Split only 2 times from right
print(f"rsplit('-', 2): {parts}")

# splitlines() - split on line breaks
text = "Line 1\nLine 2\nLine 3"
lines = text.splitlines()
print(f"splitlines(): {lines}")

# partition() - split into 3 parts
text = "name=value"
parts = text.partition('=')
print(f"partition('='): {parts}")

# join() - join list into string
fruits = ["apple", "banana", "orange"]
result = ", ".join(fruits)
print(f"', '.join(fruits): {result}")

# ============================================================================
# SECTION 6: VALIDATION METHODS (is* methods)
# ============================================================================
print("\n" + "="*60)
print("VALIDATION METHODS")
print("="*60)

# isalpha() - all alphabetic
print(f"'Hello'.isalpha(): {'Hello'.isalpha()}")
print(f"'Hello123'.isalpha(): {'Hello123'.isalpha()}")

# isdigit() - all digits
print(f"'12345'.isdigit(): {'12345'.isdigit()}")
print(f"'123.45'.isdigit(): {'123.45'.isdigit()}")

# isalnum() - alphanumeric
print(f"'Hello123'.isalnum(): {'Hello123'.isalnum()}")
print(f"'Hello 123'.isalnum(): {'Hello 123'.isalnum()}")

# isspace() - all whitespace
print(f"'   '.isspace(): {'   '.isspace()}")
print(f"' a '.isspace(): {' a '.isspace()}")

# isupper() and islower()
print(f"'HELLO'.isupper(): {'HELLO'.isupper()}")
print(f"'hello'.islower(): {'hello'.islower()}")

# istitle() - title case
print(f"'Hello World'.istitle(): {'Hello World'.istitle()}")
print(f"'Hello world'.istitle(): {'Hello world'.istitle()}")

# isdecimal(), isdigit(), isnumeric()
print(f"'123'.isdecimal(): {'123'.isdecimal()}")
print(f"'½'.isdigit(): {'½'.isdigit()}")
print(f"'Ⅳ'.isnumeric(): {'Ⅳ'.isnumeric()}")

# ============================================================================
# SECTION 7: STRING FORMATTING
# ============================================================================
print("\n" + "="*60)
print("STRING FORMATTING")
print("="*60)

name = "Alice"
age = 25
price = 19.99

# f-strings (Python 3.6+) - RECOMMENDED
print(f"Hello, {name}! You are {age} years old.")
print(f"Price: ${price:.2f}")

# format() method
print("Hello, {}! You are {} years old.".format(name, age))
print("Price: ${:.2f}".format(price))

# With named placeholders
print("Hello, {name}! You are {age} years old.".format(name=name, age=age))

# % formatting (old style)
print("Hello, %s! You are %d years old." % (name, age))
print("Price: $%.2f" % price)

# Advanced f-string formatting
number = 42
print(f"Binary: {number:b}")
print(f"Hex: {number:x}")
print(f"With commas: {1234567:,}")
print(f"Percentage: {0.856:.1%}")

# Alignment in f-strings
print(f"{'Left':<10}|")
print(f"{'Center':^10}|")
print(f"{'Right':>10}|")

# ============================================================================
# SECTION 8: ENCODING AND DECODING
# ============================================================================
print("\n" + "="*60)
print("ENCODING AND DECODING")
print("="*60)

text = "Hello, World!"

# encode() - convert string to bytes
encoded = text.encode('utf-8')
print(f"Encoded: {encoded}")
print(f"Type: {type(encoded)}")

# decode() - convert bytes to string
decoded = encoded.decode('utf-8')
print(f"Decoded: {decoded}")

# Different encodings
text = "Café"
utf8 = text.encode('utf-8')
latin1 = text.encode('latin-1')
print(f"UTF-8: {utf8}")
print(f"Latin-1: {latin1}")

# ============================================================================
# SECTION 9: STRING MANIPULATION TRICKS
# ============================================================================
print("\n" + "="*60)
print("STRING MANIPULATION TRICKS")
print("="*60)

# Reverse string
text = "Python"
reversed_text = text[::-1]
print(f"Reversed: {reversed_text}")

# Check palindrome
word = "racecar"
is_palindrome = word == word[::-1]
print(f"'{word}' is palindrome: {is_palindrome}")

# Remove vowels
text = "Hello World"
no_vowels = ''.join(char for char in text if char.lower() not in 'aeiou')
print(f"No vowels: {no_vowels}")

# Count characters
from collections import Counter
text = "hello world"
char_count = Counter(text)
print(f"Character count: {dict(char_count)}")

# Translate characters
text = "Hello World"
translation = str.maketrans("aeiou", "12345")
translated = text.translate(translation)
print(f"Translated: {translated}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Email validation (simple)
def is_valid_email(email):
    return '@' in email and '.' in email.split('@')[1]

print(f"'test@example.com' valid: {is_valid_email('test@example.com')}")
print(f"'invalid.email' valid: {is_valid_email('invalid.email')}")

# Example 2: Format phone number
def format_phone(phone):
    digits = ''.join(char for char in phone if char.isdigit())
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    return "Invalid"

print(f"\nFormat '1234567890': {format_phone('1234567890')}")
print(f"Format '123-456-7890': {format_phone('123-456-7890')}")

# Example 3: Title case (proper)
def proper_title(text):
    small_words = {'a', 'an', 'the', 'and', 'but', 'or', 'for', 'nor', 'on', 'at', 'to', 'by'}
    words = text.lower().split()
    result = []
    for i, word in enumerate(words):
        if i == 0 or word not in small_words:
            result.append(word.capitalize())
        else:
            result.append(word)
    return ' '.join(result)

title = "the lord of the rings"
print(f"\nProper title: {proper_title(title)}")

# Example 4: Extract numbers from string
text = "I have 3 apples and 5 oranges"
numbers = [int(word) for word in text.split() if word.isdigit()]
print(f"\nNumbers in '{text}': {numbers}")

# Example 5: Sanitize filename
def sanitize_filename(name):
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        name = name.replace(char, '_')
    return name.strip()

filename = "My<File>Name?.txt"
print(f"\nSanitized filename: {sanitize_filename(filename)}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Strings are immutable - methods return new strings")
print("2. Use upper(), lower(), title() for case conversion")
print("3. find(), index(), count() for searching")
print("4. split() and join() for conversion to/from lists")
print("5. strip() to remove whitespace")
print("6. f-strings are the modern way to format")
print("7. is* methods for validation")
print("8. Many string methods for common tasks")
print("="*60)
