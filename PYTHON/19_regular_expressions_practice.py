"""
PRACTICE CHALLENGE: REGULAR EXPRESSIONS
========================================

TASK: Master Text Pattern Matching

Practice using regular expressions for text processing.

REQUIREMENTS:
-------------

Part 1: Basic Pattern Matching
Use regex to:
- Find all words in a sentence
- Find all numbers in a string
- Find all capitalized words
- Extract all email addresses
- Find all URLs

Part 2: Email Validation
Create regex validator for email:
- Valid format: user@domain.ext
- Allow dots, hyphens, underscores in username
- Valid domain extensions
- Test with 10+ email addresses

Part 3: Phone Number Processing
Create functions:
- extract_phones(text): Find all phone formats
- format_phone(number): Standardize to (XXX) XXX-XXXX
- validate_phone(number): Check if valid
Support formats: 5551234567, 555-123-4567, (555) 123-4567

Part 4: Password Validation
Create strong password validator:
- At least 8 characters
- Contains uppercase letter
- Contains lowercase letter
- Contains digit
- Contains special character
Return specific error messages

Part 5: URL Processing
Create functions:
- extract_urls(text): Find all URLs
- parse_url(url): Extract protocol, domain, path
- is_valid_url(url): Validate URL format
- get_domain(url): Extract just the domain

Part 6: Data Extraction
Given text with mixed data:
- Extract all dates (MM/DD/YYYY, YYYY-MM-DD, etc.)
- Extract all prices ($X.XX, $X,XXX.XX)
- Extract all credit card numbers
- Extract all zip codes

Part 7: Text Cleaning
Create text cleaners:
- remove_extra_spaces(text): Multiple spaces -> single
- remove_special_chars(text): Keep only alphanumeric
- normalize_whitespace(text): Standardize line breaks
- strip_html_tags(text): Remove HTML tags

Part 8: Log File Parser
Parse log entries like:
"[ERROR] 2024-01-15 10:30:00 - Database connection failed"
Extract:
- Log level
- Timestamp
- Message
Create structured data from logs

Part 9: Social Media Text
Extract from social media posts:
- #hashtags
- @mentions
- URLs
- Emojis (if present)
- Phone numbers
Count and categorize each

Part 10: Find and Replace
Use regex to:
- Replace multiple spaces with single space
- Convert US dates to ISO format
- Redact email addresses (show only domain)
- Redact phone numbers (show only area code)
- Convert markdown links to HTML

BONUS CHALLENGES:
-----------------

Bonus 1: Complex Pattern Matching
Create validators for:
- IP addresses (IPv4 and IPv6)
- MAC addresses
- Social Security Numbers
- ISBN numbers

Bonus 2: Advanced Replacement
Create converters:
- Markdown to HTML
- CSV to structured data
- Convert temperature strings (°F to °C)
- Time format conversion

Bonus 3: Security Scanner
Scan text for:
- Potential email addresses
- Credit card numbers
- API keys patterns
- Private keys
- Passwords in plain text
Generate security report

HINTS:
------
1. Use raw strings: r'pattern'
2. Test patterns on regex101.com
3. \\d for digits, \\w for word chars
4. () for capture groups
5. | for alternatives (OR)
6. Compile patterns for reuse
"""

# YOUR CODE HERE

# Part 1: Basic Pattern Matching
print("="*60)
print("PART 1: BASIC PATTERN MATCHING")
print("="*60)

import re

text = "Contact us at info@example.com or call 555-1234. Visit https://example.com"

# TODO: Extract emails, phones, URLs

# Part 2: Email Validation
print("\n" + "="*60)
print("PART 2: EMAIL VALIDATION")
print("="*60)

def is_valid_email(email):
    """Validate email format"""
    # TODO: Implement regex pattern
    pass

# Test emails
emails = [
    "valid@example.com",
    "invalid.email",
    "user.name@domain.co.uk",
    "@nodomain.com",
    "missing@.com"
]

# Continue with remaining parts...
