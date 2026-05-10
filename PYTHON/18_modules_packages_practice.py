"""
PRACTICE CHALLENGE: MODULES & PACKAGES
=======================================

TASK: Organize Code with Modules and Packages

Practice creating and using modules and packages.

REQUIREMENTS:
-------------

Part 1: Create Basic Module
Create math_utils.py with:
- add(), subtract(), multiply(), divide()
- average(list)
- factorial(n)
- is_prime(n)
Import and use in main script

Part 2: Module with Classes
Create student_module.py with:
- Student class
- GradeBook class
- Helper functions
Import and create student management system

Part 3: Configuration Module
Create config.py for app settings:
- Database configuration
- API keys
- App settings
- Environment-specific configs
Load and use configuration

Part 4: Utilities Module
Create utils.py with:
- String utilities
- Date/time utilities
- File utilities
- Data validation
Organize related functions

Part 5: Create Package Structure
Create 'calculator' package:
```
calculator/
    __init__.py
    basic.py (add, subtract, multiply, divide)
    advanced.py (power, sqrt, log)
    constants.py (PI, E, etc.)
```
Import and use package modules

Part 6: Multi-level Package
Create 'webapp' package:
```
webapp/
    __init__.py
    models/
        __init__.py
        user.py
        product.py
    utils/
        __init__.py
        validators.py
        formatters.py
    api/
        __init__.py
        routes.py
```
Demonstrate imports across levels

Part 7: Module Documentation
Create well-documented module:
- Module-level docstring
- Function docstrings
- Usage examples
- Version info
- Author info

Part 8: Conditional Imports
Create module that:
- Tries to import optional dependencies
- Falls back to alternatives
- Handles import errors gracefully
- Reports available features

Part 9: Script vs Module
Create file that works both ways:
- Has reusable functions
- Has main() for script execution
- Uses if __name__ == "__main__"
- Provides CLI interface when run as script

Part 10: Real-World Application
Create 'library_system' package:
- Book management
- User management
- Transaction handling
- Reporting
Complete application structure

BONUS CHALLENGES:
-----------------

Bonus 1: Plugin System
Create extensible application:
- Plugin interface
- Dynamic plugin loading
- Plugin discovery
- Enable/disable plugins

Bonus 2: Module Testing
Create:
- Main module with functions
- Test module
- Run tests when module executed
- Generate test report

Bonus 3: Package Distribution
Create distributable package:
- setup.py
- README.md
- requirements.txt
- Package structure
- Installation instructions

HINTS:
------
1. Use __init__.py for package initialization
2. Relative imports: from . import module
3. Absolute imports: import package.module
4. __all__ controls * imports
5. Keep related code together
"""

# YOUR CODE HERE

# Part 1: Create Basic Module
print("="*60)
print("PART 1: CREATE BASIC MODULE")
print("="*60)

# Create math_utils.py file
# Then import and use it

# Part 2: Module with Classes
print("\n" + "="*60)
print("PART 2: MODULE WITH CLASSES")
print("="*60)

# Create student_module.py
# Import and use Student class

# Continue with remaining parts...

# Note: Create actual .py files for each module
# Example structure:

# math_utils.py
"""
# def add(a, b):
#     return a + b
# 
# def average(numbers):
#     return sum(numbers) / len(numbers)
"""

# Import and use:
# import math_utils
# print(math_utils.add(5, 3))
