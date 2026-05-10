"""
CONCEPT 17: DECORATORS
=======================

Decorators are a powerful feature that allows you to modify or enhance
functions and methods without changing their source code. They're a form
of metaprogramming.

KEY POINTS TO REMEMBER:
-----------------------
1. Decorators wrap functions to extend behavior
2. Syntax: @decorator_name above function definition
3. Decorators are functions that take functions as arguments
4. Can stack multiple decorators
5. functools.wraps preserves original function metadata
6. Can create decorators with arguments
7. Class decorators also possible
8. Common uses: logging, timing, caching, authentication
"""

# ============================================================================
# SECTION 1: BASIC DECORATORS
# ============================================================================
print("="*60)
print("BASIC DECORATORS")
print("="*60)

# Simple decorator
def simple_decorator(func):
    """A simple decorator that prints before and after"""
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper

# Using decorator with @ syntax
@simple_decorator
def say_hello():
    print("Hello!")

say_hello()

# Equivalent to:
# say_hello = simple_decorator(say_hello)

# ============================================================================
# SECTION 2: DECORATORS WITH ARGUMENTS
# ============================================================================
print("\n" + "="*60)
print("DECORATORS WITH ARGUMENTS")
print("="*60)

def my_decorator(func):
    """Decorator that handles function arguments"""
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}")
        return result
    return wrapper

@my_decorator
def greet(name):
    print(f"Hello, {name}!")
    return f"Greeted {name}"

result = greet("Alice")
print(f"Result: {result}")

# ============================================================================
# SECTION 3: PRESERVING METADATA
# ============================================================================
print("\n" + "="*60)
print("PRESERVING METADATA WITH functools.wraps")
print("="*60)

from functools import wraps

def better_decorator(func):
    """Decorator that preserves function metadata"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        """Wrapper function"""
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@better_decorator
def add(a, b):
    """Add two numbers"""
    return a + b

print(f"Function name: {add.__name__}")
print(f"Function doc: {add.__doc__}")
print(f"Result: {add(3, 5)}")

# ============================================================================
# SECTION 4: TIMING DECORATOR
# ============================================================================
print("\n" + "="*60)
print("TIMING DECORATOR")
print("="*60)

import time

def timing_decorator(func):
    """Measure execution time"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timing_decorator
def slow_function():
    """Simulate slow operation"""
    time.sleep(0.5)
    return "Done"

result = slow_function()

# ============================================================================
# SECTION 5: LOGGING DECORATOR
# ============================================================================
print("\n" + "="*60)
print("LOGGING DECORATOR")
print("="*60)

def log_decorator(func):
    """Log function calls with arguments"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        args_str = ', '.join(repr(a) for a in args)
        kwargs_str = ', '.join(f"{k}={v!r}" for k, v in kwargs.items())
        all_args = ', '.join(filter(None, [args_str, kwargs_str]))
        print(f"[LOG] Calling {func.__name__}({all_args})")
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__} returned {result!r}")
        return result
    return wrapper

@log_decorator
def multiply(a, b):
    return a * b

result = multiply(5, 3)

# ============================================================================
# SECTION 6: DECORATORS WITH PARAMETERS
# ============================================================================
print("\n" + "="*60)
print("DECORATORS WITH PARAMETERS")
print("="*60)

def repeat(times):
    """Decorator that repeats function execution"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            results = []
            for _ in range(times):
                result = func(*args, **kwargs)
                results.append(result)
            return results
        return wrapper
    return decorator

@repeat(times=3)
def say_hi(name):
    return f"Hi, {name}!"

results = say_hi("Bob")
print(f"Results: {results}")

# ============================================================================
# SECTION 7: CACHING DECORATOR
# ============================================================================
print("\n" + "="*60)
print("CACHING DECORATOR")
print("="*60)

def memoize(func):
    """Cache function results"""
    cache = {}
    
    @wraps(func)
    def wrapper(*args):
        if args in cache:
            print(f"[CACHE HIT] Returning cached result for {args}")
            return cache[args]
        print(f"[CACHE MISS] Computing result for {args}")
        result = func(*args)
        cache[args] = result
        return result
    return wrapper

@memoize
def fibonacci(n):
    """Calculate nth Fibonacci number"""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(f"fibonacci(10) = {fibonacci(10)}")
print(f"fibonacci(10) again = {fibonacci(10)}")  # Cached

# Using functools.lru_cache (built-in)
from functools import lru_cache

@lru_cache(maxsize=128)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(f"\nfib(15) = {fib(15)}")
print(f"Cache info: {fib.cache_info()}")

# ============================================================================
# SECTION 8: VALIDATION DECORATOR
# ============================================================================
print("\n" + "="*60)
print("VALIDATION DECORATOR")
print("="*60)

def validate_positive(func):
    """Ensure all arguments are positive"""
    @wraps(func)
    def wrapper(*args):
        for arg in args:
            if not isinstance(arg, (int, float)) or arg <= 0:
                raise ValueError(f"All arguments must be positive numbers, got {arg}")
        return func(*args)
    return wrapper

@validate_positive
def calculate_average(*numbers):
    return sum(numbers) / len(numbers)

try:
    print(f"Average: {calculate_average(5, 10, 15)}")
    print(f"Average with negative: {calculate_average(5, -10, 15)}")
except ValueError as e:
    print(f"Validation error: {e}")

# ============================================================================
# SECTION 9: CLASS DECORATORS
# ============================================================================
print("\n" + "="*60)
print("CLASS DECORATORS")
print("="*60)

def singleton(cls):
    """Ensure only one instance of class exists"""
    instances = {}
    
    @wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class Database:
    """Database connection (singleton)"""
    def __init__(self):
        print("Creating database connection")
        self.connection = "DB Connection"

db1 = Database()
db2 = Database()
print(f"Same instance? {db1 is db2}")

# ============================================================================
# SECTION 10: STACKING DECORATORS
# ============================================================================
print("\n" + "="*60)
print("STACKING DECORATORS")
print("="*60)

@timing_decorator
@log_decorator
def complex_operation(x, y):
    """Multiple decorators applied"""
    time.sleep(0.1)
    return x ** y

result = complex_operation(2, 10)

# ============================================================================
# SECTION 11: PROPERTY DECORATORS (REVISITED)
# ============================================================================
print("\n" + "="*60)
print("PROPERTY DECORATORS")
print("="*60)

class Circle:
    """Circle with property decorators"""
    
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        """Get radius"""
        return self._radius
    
    @radius.setter
    def radius(self, value):
        """Set radius with validation"""
        if value <= 0:
            raise ValueError("Radius must be positive")
        self._radius = value
    
    @property
    def area(self):
        """Calculate area (computed property)"""
        return 3.14159 * self._radius ** 2
    
    @property
    def circumference(self):
        """Calculate circumference"""
        return 2 * 3.14159 * self._radius

circle = Circle(5)
print(f"Radius: {circle.radius}")
print(f"Area: {circle.area:.2f}")
print(f"Circumference: {circle.circumference:.2f}")

circle.radius = 10
print(f"\nAfter radius change:")
print(f"Area: {circle.area:.2f}")

# ============================================================================
# SECTION 12: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Retry decorator
def retry(max_attempts=3, delay=1):
    """Retry failed function calls"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"Attempt {attempt + 1} failed: {e}. Retrying...")
                    time.sleep(delay)
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.5)
def unreliable_function():
    import random
    if random.random() < 0.7:
        raise ConnectionError("Network error")
    return "Success!"

try:
    result = unreliable_function()
    print(f"Result: {result}")
except ConnectionError as e:
    print(f"Failed after retries: {e}")

# Example 2: Type checking decorator
def type_check(*expected_types):
    """Check argument types"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args):
            for arg, expected_type in zip(args, expected_types):
                if not isinstance(arg, expected_type):
                    raise TypeError(f"Expected {expected_type}, got {type(arg)}")
            return func(*args)
        return wrapper
    return decorator

@type_check(int, int)
def add_integers(a, b):
    return a + b

print(f"\n5 + 3 = {add_integers(5, 3)}")
try:
    add_integers("5", 3)
except TypeError as e:
    print(f"Type error: {e}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Decorators modify function behavior without changing code")
print("2. Use @decorator_name syntax")
print("3. Decorators are higher-order functions")
print("4. Use @wraps to preserve function metadata")
print("5. Can pass arguments to decorators")
print("6. Can stack multiple decorators")
print("7. Common uses: logging, timing, caching, validation")
print("8. @property makes methods act like attributes")
print("="*60)
