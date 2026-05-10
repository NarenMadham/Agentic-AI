"""
CONCEPT 18: MODULES & PACKAGES
===============================

Modules are files containing Python code. Packages are collections of
modules. They help organize code and enable reusability.

KEY POINTS TO REMEMBER:
-----------------------
1. Module = single .py file
2. Package = directory with __init__.py
3. import module_name
4. from module import specific_item
5. import module as alias
6. __name__ == "__main__" for script execution
7. sys.path shows where Python looks for modules
8. Can create custom modules and packages
"""

# ============================================================================
# SECTION 1: IMPORTING MODULES
# ============================================================================
print("="*60)
print("IMPORTING MODULES")
print("="*60)

# Standard library imports
import math
import random
import datetime

print(f"Pi: {math.pi}")
print(f"Random number: {random.randint(1, 100)}")
print(f"Current time: {datetime.datetime.now()}")

# Import specific items
from math import sqrt, ceil, floor
print(f"\nsqrt(16): {sqrt(16)}")
print(f"ceil(4.3): {ceil(4.3)}")
print(f"floor(4.7): {floor(4.7)}")

# Import with alias
import numpy as np  # Common practice
import pandas as pd  # Common practice

# Would work if numpy installed:
# arr = np.array([1, 2, 3])

# ============================================================================
# SECTION 2: CREATING A SIMPLE MODULE
# ============================================================================
print("\n" + "="*60)
print("CREATING CUSTOM MODULES")
print("="*60)

# Create a simple module file
module_code = '''"""
my_math_module.py
Custom math utilities
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def factorial(n):
    """Calculate factorial"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Module-level variable
PI = 3.14159

# This runs when module is imported
print("my_math_module loaded!")
'''

# Write to file
with open("my_math_module.py", "w") as f:
    f.write(module_code)

# Now import and use it
import my_math_module

print(f"5 + 3 = {my_math_module.add(5, 3)}")
print(f"4 * 7 = {my_math_module.multiply(4, 7)}")
print(f"5! = {my_math_module.factorial(5)}")
print(f"PI from module: {my_math_module.PI}")

# ============================================================================
# SECTION 3: DIFFERENT IMPORT STYLES
# ============================================================================
print("\n" + "="*60)
print("DIFFERENT IMPORT STYLES")
print("="*60)

# Style 1: Import entire module
import random as rnd
print(f"Random choice: {rnd.choice(['apple', 'banana', 'orange'])}")

# Style 2: Import specific functions
from random import randint, shuffle
print(f"Random int: {randint(1, 10)}")

# Style 3: Import everything (NOT recommended)
# from random import *  # Pollutes namespace!

# Style 4: Import multiple items
from datetime import datetime, timedelta
now = datetime.now()
tomorrow = now + timedelta(days=1)
print(f"Tomorrow: {tomorrow.date()}")

# ============================================================================
# SECTION 4: __name__ AND __main__
# ============================================================================
print("\n" + "="*60)
print("__name__ AND __main__")
print("="*60)

# Create a module that can run as script
script_code = '''"""
runnable_module.py
Module that can also run as script
"""

def process_data(data):
    """Process some data"""
    return [x * 2 for x in data]

def main():
    """Main function"""
    data = [1, 2, 3, 4, 5]
    result = process_data(data)
    print(f"Processed: {result}")

# This only runs when file is executed directly
if __name__ == "__main__":
    print("Running as script!")
    main()
else:
    print("Imported as module!")
'''

with open("runnable_module.py", "w") as f:
    f.write(script_code)

# Import it (won't run main)
import runnable_module
result = runnable_module.process_data([10, 20, 30])
print(f"Result: {result}")

# ============================================================================
# SECTION 5: CREATING A PACKAGE
# ============================================================================
print("\n" + "="*60)
print("CREATING A PACKAGE")
print("="*60)

import os

# Create package directory structure
os.makedirs("my_package", exist_ok=True)

# Create __init__.py
init_code = '''"""
my_package - A custom Python package
"""

# Package initialization
print("Initializing my_package...")

# Import submodules
from . import utils
from . import math_tools

# Define what's available when using "from my_package import *"
__all__ = ['utils', 'math_tools']

# Package-level variable
VERSION = "1.0.0"
'''

with open("my_package/__init__.py", "w") as f:
    f.write(init_code)

# Create utils submodule
utils_code = '''"""
Utility functions
"""

def format_currency(amount):
    """Format amount as currency"""
    return f"${amount:,.2f}"

def format_percentage(value):
    """Format value as percentage"""
    return f"{value:.1%}"
'''

with open("my_package/utils.py", "w") as f:
    f.write(utils_code)

# Create math_tools submodule
math_tools_code = '''"""
Mathematical tools
"""

def is_prime(n):
    """Check if number is prime"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    """Generate first n Fibonacci numbers"""
    fib = [0, 1]
    for _ in range(n - 2):
        fib.append(fib[-1] + fib[-2])
    return fib[:n]
'''

with open("my_package/math_tools.py", "w") as f:
    f.write(math_tools_code)

# Now import and use the package
import my_package
from my_package import utils, math_tools

print(f"\nPackage version: {my_package.VERSION}")
print(f"Formatted currency: {utils.format_currency(1234.56)}")
print(f"Is 17 prime? {math_tools.is_prime(17)}")
print(f"First 8 Fibonacci: {math_tools.fibonacci(8)}")

# ============================================================================
# SECTION 6: MODULE SEARCH PATH
# ============================================================================
print("\n" + "="*60)
print("MODULE SEARCH PATH")
print("="*60)

import sys

print("Python searches for modules in:")
for i, path in enumerate(sys.path[:5], 1):
    print(f"{i}. {path}")

# Add custom path
custom_path = "C:/my_modules"
if custom_path not in sys.path:
    sys.path.append(custom_path)
    print(f"\nAdded custom path: {custom_path}")

# ============================================================================
# SECTION 7: COMMON STANDARD LIBRARY MODULES
# ============================================================================
print("\n" + "="*60)
print("COMMON STANDARD LIBRARY MODULES")
print("="*60)

# os - Operating system interface
import os
print(f"Current directory: {os.getcwd()}")
print(f"Files: {os.listdir('.')[:3]}...")

# sys - System-specific parameters
print(f"\nPython version: {sys.version.split()[0]}")
print(f"Platform: {sys.platform}")

# datetime - Date and time
from datetime import datetime, date, time
print(f"\nCurrent datetime: {datetime.now()}")
print(f"Today: {date.today()}")

# json - JSON encoder/decoder
import json
data = {"name": "Alice", "age": 25}
json_string = json.dumps(data)
print(f"\nJSON: {json_string}")

# pathlib - Object-oriented filesystem paths
from pathlib import Path
current = Path('.')
print(f"\nCurrent path: {current.absolute()}")

# collections - Specialized container datatypes
from collections import Counter, defaultdict
counter = Counter(['a', 'b', 'a', 'c', 'b', 'a'])
print(f"\nCounter: {counter}")

# itertools - Iterator functions
from itertools import combinations
combos = list(combinations([1, 2, 3], 2))
print(f"Combinations: {combos}")

# ============================================================================
# SECTION 8: RELOADING MODULES
# ============================================================================
print("\n" + "="*60)
print("RELOADING MODULES")
print("="*60)

# Modules are cached after first import
import importlib

# Reload a module
importlib.reload(my_math_module)
print("Module reloaded!")

# ============================================================================
# SECTION 9: MODULE ATTRIBUTES
# ============================================================================
print("\n" + "="*60)
print("MODULE ATTRIBUTES")
print("="*60)

# Every module has special attributes
print(f"Module name: {my_math_module.__name__}")
print(f"Module doc: {my_math_module.__doc__}")
print(f"Module file: {my_math_module.__file__}")

# dir() shows all attributes
print(f"\nModule contents: {dir(my_math_module)}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example: Configuration module
config_code = '''"""
config.py - Application configuration
"""

# Database settings
DATABASE = {
    "host": "localhost",
    "port": 5432,
    "database": "myapp",
    "user": "admin"
}

# API settings
API_KEY = "your-api-key-here"
API_URL = "https://api.example.com"

# Application settings
DEBUG = True
LOG_LEVEL = "INFO"
MAX_RETRIES = 3

def get_database_url():
    """Generate database URL"""
    return f"postgresql://{DATABASE['user']}@{DATABASE['host']}:{DATABASE['port']}/{DATABASE['database']}"
'''

with open("config.py", "w") as f:
    f.write(config_code)

# Use configuration
import config
print(f"Debug mode: {config.DEBUG}")
print(f"Database URL: {config.get_database_url()}")

# Example: Utilities module
utils_module_code = '''"""
app_utils.py - Application utilities
"""

from datetime import datetime

def timestamp():
    """Get current timestamp"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def validate_email(email):
    """Simple email validation"""
    return '@' in email and '.' in email.split('@')[1]

def format_file_size(bytes):
    """Format bytes as human-readable size"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes < 1024:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024
    return f"{bytes:.2f} TB"

class Logger:
    """Simple logger"""
    def __init__(self, name):
        self.name = name
    
    def log(self, message):
        print(f"[{timestamp()}] [{self.name}] {message}")
'''

with open("app_utils.py", "w") as f:
    f.write(utils_module_code)

# Use utilities
import app_utils
logger = app_utils.Logger("MyApp")
logger.log("Application started")
print(f"Email valid: {app_utils.validate_email('test@example.com')}")
print(f"File size: {app_utils.format_file_size(1234567)}")

# Cleanup
import time
time.sleep(0.1)  # Ensure files are closed
try:
    os.remove("my_math_module.py")
    os.remove("runnable_module.py")
    os.remove("config.py")
    os.remove("app_utils.py")
    import shutil
    shutil.rmtree("my_package")
    print("\n[Cleanup: Created files removed]")
except:
    pass

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Modules organize code into separate files")
print("2. Packages organize modules into directories")
print("3. import module_name to use a module")
print("4. from module import item for specific imports")
print("5. __name__ == '__main__' for script vs import")
print("6. __init__.py makes a directory a package")
print("7. Standard library has many useful modules")
print("8. Can create custom modules and packages")
print("="*60)
