"""
CONCEPT 13: EXCEPTION HANDLING
===============================

Exception handling allows your program to deal with errors gracefully
instead of crashing. It's essential for writing robust, production-ready code.

KEY POINTS TO REMEMBER:
-----------------------
1. Exceptions are errors detected during execution
2. Use try-except to catch and handle exceptions
3. Multiple except blocks can handle different exceptions
4. else block runs if no exception occurs
5. finally block always runs (cleanup code)
6. raise keyword throws exceptions
7. Create custom exceptions by inheriting from Exception
8. Don't catch all exceptions blindly - be specific
"""

# ============================================================================
# SECTION 1: BASIC TRY-EXCEPT
# ============================================================================
print("="*60)
print("BASIC TRY-EXCEPT")
print("="*60)

# Without exception handling (would crash)
# result = 10 / 0  # ZeroDivisionError!

# With exception handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
    result = None

print(f"Result: {result}")

# Another example
try:
    number = int("not a number")
except ValueError:
    print("Error: Invalid number format!")
    number = 0

print(f"Number: {number}")

# ============================================================================
# SECTION 2: CATCHING MULTIPLE EXCEPTIONS
# ============================================================================
print("\n" + "="*60)
print("MULTIPLE EXCEPTION TYPES")
print("="*60)

# Multiple except blocks
def divide_numbers(a, b):
    try:
        result = int(a) / int(b)
        return result
    except ValueError:
        print("Error: Invalid number format")
        return None
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
        return None

print(f"10 / 2 = {divide_numbers(10, 2)}")
print(f"10 / 0 = {divide_numbers(10, 0)}")
print(f"10 / 'abc' = {divide_numbers(10, 'abc')}")

# Multiple exceptions in one block
try:
    value = int("123")
    result = 100 / value
except (ValueError, ZeroDivisionError) as e:
    print(f"Error occurred: {e}")

# ============================================================================
# SECTION 3: EXCEPTION OBJECT
# ============================================================================
print("\n" + "="*60)
print("EXCEPTION OBJECT")
print("="*60)

try:
    numbers = [1, 2, 3]
    print(numbers[10])  # IndexError
except IndexError as e:
    print(f"Exception type: {type(e).__name__}")
    print(f"Exception message: {e}")
    print(f"Exception args: {e.args}")

# Getting detailed error information
try:
    result = 10 / 0
except Exception as e:
    print(f"\nCaught exception: {type(e).__name__}")
    print(f"Message: {str(e)}")

# ============================================================================
# SECTION 4: TRY-EXCEPT-ELSE
# ============================================================================
print("\n" + "="*60)
print("TRY-EXCEPT-ELSE")
print("="*60)

# else block runs only if no exception occurs
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero!")
    else:
        print(f"Division successful: {a} / {b} = {result}")
        return result

safe_divide(10, 2)
safe_divide(10, 0)

# ============================================================================
# SECTION 5: TRY-EXCEPT-FINALLY
# ============================================================================
print("\n" + "="*60)
print("TRY-EXCEPT-FINALLY")
print("="*60)

# finally block always executes (cleanup code)
def read_file(filename):
    file = None
    try:
        file = open(filename, 'r')
        content = file.read()
        return content
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        return None
    finally:
        print("Cleanup: Closing file if open")
        if file:
            file.close()

print("\nAttempting to read existing file:")
read_file("sample.txt")

print("\nAttempting to read non-existent file:")
read_file("nonexistent.txt")

# ============================================================================
# SECTION 6: RAISING EXCEPTIONS
# ============================================================================
print("\n" + "="*60)
print("RAISING EXCEPTIONS")
print("="*60)

# Raise an exception
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age too high - please check input")
    return f"Valid age: {age}"

try:
    print(validate_age(25))
    print(validate_age(-5))
except ValueError as e:
    print(f"Validation error: {e}")

# Re-raising exceptions
def process_data(data):
    try:
        result = int(data)
        return result
    except ValueError:
        print("Logging error...")
        raise  # Re-raise the same exception

try:
    process_data("invalid")
except ValueError:
    print("Caught re-raised exception")

# ============================================================================
# SECTION 7: CUSTOM EXCEPTIONS
# ============================================================================
print("\n" + "="*60)
print("CUSTOM EXCEPTIONS")
print("="*60)

# Define custom exception classes
class InsufficientFundsError(Exception):
    """Raised when account has insufficient funds"""
    pass

class InvalidAccountError(Exception):
    """Raised when account number is invalid"""
    pass

class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance
    
    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Cannot withdraw ${amount}. Balance: ${self.balance}"
            )
        self.balance -= amount
        return self.balance
    
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

# Using custom exceptions
account = BankAccount("12345", 100)

try:
    print(f"Initial balance: ${account.balance}")
    account.withdraw(50)
    print(f"After $50 withdrawal: ${account.balance}")
    account.withdraw(100)  # This will fail
except InsufficientFundsError as e:
    print(f"Transaction failed: {e}")

# ============================================================================
# SECTION 8: EXCEPTION HIERARCHY
# ============================================================================
print("\n" + "="*60)
print("EXCEPTION HIERARCHY")
print("="*60)

# Catch more specific exceptions first!
def process_input(value):
    try:
        number = int(value)
        result = 100 / number
        return result
    except ValueError:
        print("ValueError: Not a valid number")
    except ZeroDivisionError:
        print("ZeroDivisionError: Division by zero")
    except Exception as e:
        print(f"Unexpected error: {e}")

print("Test with valid input:")
process_input("10")

print("\nTest with invalid input:")
process_input("abc")

print("\nTest with zero:")
process_input("0")

# ============================================================================
# SECTION 9: COMMON EXCEPTIONS
# ============================================================================
print("\n" + "="*60)
print("COMMON EXCEPTIONS")
print("="*60)

print("Common built-in exceptions:")
exceptions = {
    "ValueError": "Invalid value (e.g., int('abc'))",
    "TypeError": "Wrong type (e.g., '2' + 2)",
    "KeyError": "Key not in dictionary",
    "IndexError": "Index out of range",
    "ZeroDivisionError": "Division by zero",
    "FileNotFoundError": "File doesn't exist",
    "AttributeError": "Attribute doesn't exist",
    "ImportError": "Module can't be imported",
    "KeyboardInterrupt": "User pressed Ctrl+C",
    "MemoryError": "Out of memory",
    "OverflowError": "Number too large",
    "RuntimeError": "General runtime error",
}

for exc, desc in exceptions.items():
    print(f"  {exc}: {desc}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Safe input
def get_integer_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("Error: Please enter a valid integer")

# Simulated for demonstration
print("Example: Safe integer input function created")

# Example 2: Configuration loader
def load_config(filename):
    import json
    try:
        with open(filename, 'r') as file:
            config = json.load(file)
        return config
    except FileNotFoundError:
        print(f"Config file not found. Creating default config.")
        default_config = {"debug": False, "port": 8000}
        with open(filename, 'w') as file:
            json.dump(default_config, file)
        return default_config
    except json.JSONDecodeError:
        print(f"Invalid JSON in config file")
        return {}

# Example 3: Retry mechanism
def fetch_data_with_retry(url, max_retries=3):
    import time
    
    for attempt in range(max_retries):
        try:
            # Simulated network call
            if attempt < 2:
                raise ConnectionError("Network error")
            return {"data": "Success!"}
        except ConnectionError as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                print(f"Retrying in {wait_time}s...")
                time.sleep(wait_time)
            else:
                print("Max retries reached. Giving up.")
                raise

result = fetch_data_with_retry("http://example.com")
print(f"Result: {result}")

# Example 4: Input validation
class User:
    def __init__(self, username, email, age):
        self.username = self.validate_username(username)
        self.email = self.validate_email(email)
        self.age = self.validate_age(age)
    
    @staticmethod
    """
    Validate a username according to specific criteria.

    This method is used to ensure that usernames meet minimum security and format requirements
    before being stored or processed in the system. It enforces two key constraints:
    1. Minimum length requirement to prevent excessively short usernames
    2. Alphanumeric-only restriction to maintain consistency and avoid special characters that could cause issues

    Args:
        username (str): The username string to be validated.

    Returns:
        str: The validated username if all checks pass.

    Raises:
        ValueError: If the username is empty, None, or less than 3 characters long.
        ValueError: If the username contains non-alphanumeric characters.

    Why it's used:
    - Prevents invalid or malicious input from entering the system
    - Ensures data consistency across the application
    - Improves user experience by providing clear validation feedback
    - Reduces potential security vulnerabilities from unvalidated user input
    """
    def validate_username(username):
        if not username or len(username) < 3:
            raise ValueError("Username must be at least 3 characters")
        if not username.isalnum():
            raise ValueError("Username must be alphanumeric")
        return username
    
    @staticmethod
    def validate_email(email):
        if '@' not in email or '.' not in email:
            raise ValueError("Invalid email format")
        return email
    
    @staticmethod
    def validate_age(age):
        if not isinstance(age, int):
            raise TypeError("Age must be an integer")
        if age < 0 or age > 150:
            raise ValueError("Age must be between 0 and 150")
        return age

try:
    user = User("alice", "alice@example.com", 25)
    print(f"\nUser created: {user.username}")
except (ValueError, TypeError) as e:
    print(f"User creation failed: {e}")

try:
    invalid_user = User("ab", "invalid-email", 25)
except ValueError as e:
    print(f"User creation failed: {e}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Use try-except to handle errors gracefully")
print("2. Catch specific exceptions, not generic Exception")
print("3. Use finally for cleanup code that must run")
print("4. Use else for code that runs only if no exception")
print("5. Create custom exceptions for domain-specific errors")
print("6. raise to throw exceptions")
print("7. Don't catch exceptions you can't handle properly")
print("8. Log exceptions for debugging")
print("="*60)
