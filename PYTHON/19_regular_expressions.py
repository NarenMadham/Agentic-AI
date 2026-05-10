"""
CONCEPT 19: REGULAR EXPRESSIONS (REGEX)
========================================

Regular expressions are powerful patterns for searching and manipulating
text. Python's 're' module provides regex functionality.

KEY POINTS TO REMEMBER:
-----------------------
1. import re to use regex
2. Patterns define what to match
3. Special characters: . * + ? [] {} () | \
4. re.search() finds first match
5. re.findall() finds all matches
6. re.sub() replaces matches
7. re.compile() pre-compiles patterns
8. Raw strings r"pattern" prevent escape issues
"""

# ============================================================================
# SECTION 1: BASIC PATTERN MATCHING
# ============================================================================
print("="*60)
print("BASIC PATTERN MATCHING")
print("="*60)

import re

text = "The quick brown fox jumps over the lazy dog"

# search() - find first match
match = re.search(r"fox", text)
if match:
    print(f"Found 'fox' at position {match.start()}-{match.end()}")

# match() - match at beginning
match = re.match(r"The", text)
print(f"Text starts with 'The': {match is not None}")

# findall() - find all matches
words = re.findall(r"\w+", text)
print(f"Words: {words}")

# ============================================================================
# SECTION 2: SPECIAL CHARACTERS
# ============================================================================
print("\n" + "="*60)
print("SPECIAL CHARACTERS")
print("="*60)

# . matches any character (except newline)
print("Dot (.) - any character:")
print(re.findall(r"f.x", "fox fix fax f x"))

# * matches 0 or more
print("\n* - zero or more:")
print(re.findall(r"ab*c", "ac abc abbbc abbbbbbc"))

# + matches 1 or more
print("\n+ - one or more:")
print(re.findall(r"ab+c", "ac abc abbbc"))

# ? matches 0 or 1
print("\n? - zero or one:")
print(re.findall(r"colou?r", "color colour"))

# ============================================================================
# SECTION 3: CHARACTER CLASSES
# ============================================================================
print("\n" + "="*60)
print("CHARACTER CLASSES")
print("="*60)

text = "abc123XYZ_@#$"

# [abc] matches any of a, b, or c
print(f"[aeiou]: {re.findall(r'[aeiou]', 'hello world')}")

# [a-z] matches any lowercase letter
print(f"[a-z]: {re.findall(r'[a-z]+', text)}")

# [A-Z] matches any uppercase letter
print(f"[A-Z]: {re.findall(r'[A-Z]+', text)}")

# [0-9] matches any digit
print(f"[0-9]: {re.findall(r'[0-9]+', text)}")

# [^abc] matches anything except a, b, or c
print(f"[^a-z]: {re.findall(r'[^a-z]+', 'Hello123World')}")

# ============================================================================
# SECTION 4: PREDEFINED CHARACTER CLASSES
# ============================================================================
print("\n" + "="*60)
print("PREDEFINED CHARACTER CLASSES")
print("="*60)

text = "Hello 123 World_456"

# \d matches any digit [0-9]
print(f"\\d (digits): {re.findall(r'\d+', text)}")

# \D matches any non-digit
print(f"\\D (non-digits): {re.findall(r'\D+', text)}")

# \w matches word characters [a-zA-Z0-9_]
print(f"\\w (word chars): {re.findall(r'\w+', text)}")

# \W matches non-word characters
print(f"\\W (non-word): {re.findall(r'\W+', text)}")

# \s matches whitespace
print(f"\\s (whitespace): {re.findall(r'\s+', text)}")

# \S matches non-whitespace
print(f"\\S (non-whitespace): {re.findall(r'\S+', text)}")

# ============================================================================
# SECTION 5: ANCHORS
# ============================================================================
print("\n" + "="*60)
print("ANCHORS")
print("="*60)

# ^ matches start of string
print(f"^Hello: {re.search(r'^Hello', 'Hello World') is not None}")
print(f"^World: {re.search(r'^World', 'Hello World') is not None}")

# $ matches end of string
print(f"World$: {re.search(r'World$', 'Hello World') is not None}")

# \b matches word boundary
text = "cat cats scatter"
print(f"\\bcat\\b: {re.findall(r'\bcat\b', text)}")
print(f"cat (no boundary): {re.findall(r'cat', text)}")

# ============================================================================
# SECTION 6: QUANTIFIERS
# ============================================================================
print("\n" + "="*60)
print("QUANTIFIERS")
print("="*60)

# {n} exactly n times
print(f"a{{3}}: {re.findall(r'a{3}', 'aa aaa aaaa')}")

# {n,} n or more times
print(f"a{{2,}}: {re.findall(r'a{2,}', 'a aa aaa aaaa')}")

# {n,m} between n and m times
print(f"a{{2,3}}: {re.findall(r'a{2,3}', 'a aa aaa aaaa')}")

# ============================================================================
# SECTION 7: GROUPS AND CAPTURING
# ============================================================================
print("\n" + "="*60)
print("GROUPS AND CAPTURING")
print("="*60)

# () creates a capture group
phone = "Contact: (555) 123-4567"
match = re.search(r'\((\d{3})\) (\d{3})-(\d{4})', phone)
if match:
    print(f"Area code: {match.group(1)}")
    print(f"Exchange: {match.group(2)}")
    print(f"Number: {match.group(3)}")
    print(f"Full match: {match.group(0)}")

# Named groups
match = re.search(r'(?P<area>\d{3})-(?P<exchange>\d{3})-(?P<number>\d{4})', "555-123-4567")
if match:
    print(f"\nNamed groups: {match.groupdict()}")

# ============================================================================
# SECTION 8: SEARCH AND REPLACE
# ============================================================================
print("\n" + "="*60)
print("SEARCH AND REPLACE")
print("="*60)

text = "Hello World! Hello Python!"

# sub() - replace all matches
result = re.sub(r"Hello", "Hi", text)
print(f"Replace 'Hello' with 'Hi': {result}")

# sub() with count
result = re.sub(r"Hello", "Hi", text, count=1)
print(f"Replace first 'Hello': {result}")

# sub() with function
def upper_match(match):
    return match.group(0).upper()

text = "hello world"
result = re.sub(r'\b\w+\b', upper_match, text)
print(f"Uppercase words: {result}")

# ============================================================================
# SECTION 9: COMPILING PATTERNS
# ============================================================================
print("\n" + "="*60)
print("COMPILING PATTERNS")
print("="*60)

# Compile pattern for reuse
email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')

text = "Contact us at info@example.com or support@test.org"
emails = email_pattern.findall(text)
print(f"Email addresses: {emails}")

# Compile with flags
pattern = re.compile(r'hello', re.IGNORECASE)
print(f"Case insensitive: {pattern.findall('Hello HELLO hello')}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Email validation
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

print("Email validation:")
for email in ["test@example.com", "invalid.email", "user@domain.co.uk"]:
    print(f"  {email}: {is_valid_email(email)}")

# Example 2: Phone number extraction
def extract_phone_numbers(text):
    pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    return re.findall(pattern, text)

text = "Call me at (555) 123-4567 or 555.987.6543"
phones = extract_phone_numbers(text)
print(f"\nPhone numbers: {phones}")

# Example 3: URL extraction
def extract_urls(text):
    pattern = r'https?://[^\s]+'
    return re.findall(pattern, text)

text = "Visit https://example.com or http://test.org for more info"
urls = extract_urls(text)
print(f"\nURLs: {urls}")

# Example 4: Clean whitespace
def clean_whitespace(text):
    # Replace multiple spaces with single space
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

messy = "Hello    World!   Extra    spaces."
clean = clean_whitespace(messy)
print(f"\nCleaned text: '{clean}'")

# Example 5: Extract hashtags
def extract_hashtags(text):
    return re.findall(r'#\w+', text)

tweet = "Love #Python! #Programming is #fun"
tags = extract_hashtags(tweet)
print(f"\nHashtags: {tags}")

# Example 6: Validate password
def is_strong_password(password):
    """Password must have: 8+ chars, uppercase, lowercase, digit, special char"""
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False
    return True

print("\nPassword validation:")
for pwd in ["weak", "StrongPass1!", "NoDigit!", "nouppercas1!"]:
    print(f"  {pwd}: {is_strong_password(pwd)}")

# Example 7: Parse log entries
log = "[ERROR] 2024-01-15 10:30:00 - Database connection failed"
match = re.search(r'\[(\w+)\] (\S+ \S+) - (.+)', log)
if match:
    level, timestamp, message = match.groups()
    print(f"\nLog entry:")
    print(f"  Level: {level}")
    print(f"  Time: {timestamp}")
    print(f"  Message: {message}")

# Example 8: Extract numbers from text
def extract_numbers(text):
    # Match integers and floats
    return [float(x) for x in re.findall(r'-?\d+\.?\d*', text)]

text = "The temperature is -5.5 degrees and rising to 10.2 degrees"
numbers = extract_numbers(text)
print(f"\nNumbers from text: {numbers}")

# Example 9: Replace phone number format
def format_phone(phone):
    # Convert any format to (XXX) XXX-XXXX
    digits = re.sub(r'\D', '', phone)
    if len(digits) == 10:
        return f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    return phone

print("\nPhone formatting:")
for phone in ["5551234567", "555-123-4567", "(555) 123-4567"]:
    print(f"  {phone} -> {format_phone(phone)}")

# Example 10: Extract code blocks
text = "Here's code: `print('hello')` and more `x = 5`"
code_blocks = re.findall(r'`([^`]+)`', text)
print(f"\nCode blocks: {code_blocks}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. import re for regex functionality")
print("2. Use raw strings r'pattern' for regex patterns")
print("3. . * + ? [] {} () | \\ are special characters")
print("4. \\d \\w \\s for common patterns")
print("5. ^ and $ for anchors")
print("6. () for capture groups")
print("7. re.search(), re.findall(), re.sub()")
print("8. Compile patterns for better performance")
print("="*60)
