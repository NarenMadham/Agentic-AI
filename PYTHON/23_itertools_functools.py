"""
CONCEPT 23: ITERTOOLS & FUNCTOOLS
==================================

itertools provides efficient iterators for complex iterations.
functools provides higher-order functions and operations.

KEY POINTS TO REMEMBER:
-----------------------
1. itertools for efficient iteration
2. count, cycle, repeat for infinite iterators
3. chain, zip_longest for combining iterables
4. permutations, combinations for math operations
5. functools.reduce for aggregation
6. functools.partial for partial application
7. functools.lru_cache for memoization
8. functools.wraps for decorator preservation
"""

# ============================================================================
# SECTION 1: INFINITE ITERATORS
# ============================================================================
print("="*60)
print("INFINITE ITERATORS")
print("="*60)

import itertools

# count - infinite counter
print("count(10, 2) - first 5:")
for i, val in enumerate(itertools.count(10, 2)):
    if i >= 5:
        break
    print(f"  {val}")

# cycle - repeat sequence infinitely
print("\ncycle([1, 2, 3]) - first 7:")
for i, val in enumerate(itertools.cycle([1, 2, 3])):
    if i >= 7:
        break
    print(f"  {val}")

# repeat - repeat value
print("\nrepeat('A', 3):")
for val in itertools.repeat('A', 3):
    print(f"  {val}")

# ============================================================================
# SECTION 2: COMBINATORIC ITERATORS
# ============================================================================
print("\n" + "="*60)
print("COMBINATORIC ITERATORS")
print("="*60)

# product - Cartesian product
print("product([1, 2], ['a', 'b']):")
for item in itertools.product([1, 2], ['a', 'b']):
    print(f"  {item}")

# permutations - all orderings
print("\npermutations([1, 2, 3], 2):")
for perm in itertools.permutations([1, 2, 3], 2):
    print(f"  {perm}")

# combinations - unique selections (order doesn't matter)
print("\ncombinations([1, 2, 3, 4], 2):")
for comb in itertools.combinations([1, 2, 3, 4], 2):
    print(f"  {comb}")

# combinations_with_replacement
print("\ncombinations_with_replacement([1, 2], 2):")
for comb in itertools.combinations_with_replacement([1, 2], 2):
    print(f"  {comb}")

# ============================================================================
# SECTION 3: ITERATORS THAT TERMINATE
# ============================================================================
print("\n" + "="*60)
print("ITERATORS THAT TERMINATE")
print("="*60)

# chain - combine iterables
print("chain([1, 2], [3, 4], [5, 6]):")
for val in itertools.chain([1, 2], [3, 4], [5, 6]):
    print(f"  {val}")

# compress - filter by selector
print("\ncompress('ABCDEF', [1, 0, 1, 0, 1, 1]):")
for val in itertools.compress('ABCDEF', [1, 0, 1, 0, 1, 1]):
    print(f"  {val}")

# dropwhile - drop until condition false
print("\ndropwhile(lambda x: x < 5, [1, 3, 5, 2, 6]):")
for val in itertools.dropwhile(lambda x: x < 5, [1, 3, 5, 2, 6]):
    print(f"  {val}")

# takewhile - take until condition false
print("\ntakewhile(lambda x: x < 5, [1, 3, 5, 2, 6]):")
for val in itertools.takewhile(lambda x: x < 5, [1, 3, 5, 2, 6]):
    print(f"  {val}")

# ============================================================================
# SECTION 4: GROUPING AND SLICING
# ============================================================================
print("\n" + "="*60)
print("GROUPING AND SLICING")
print("="*60)

# groupby - group consecutive equal elements
data = [('A', 1), ('A', 2), ('B', 3), ('B', 4), ('A', 5)]
print("groupby by first element:")
for key, group in itertools.groupby(data, key=lambda x: x[0]):
    print(f"  {key}: {list(group)}")

# islice - slice iterator
print("\nislice(range(10), 2, 8, 2):")
for val in itertools.islice(range(10), 2, 8, 2):
    print(f"  {val}")

# zip_longest - zip with fill value
print("\nzip_longest([1, 2], ['a', 'b', 'c'], fillvalue=0):")
for item in itertools.zip_longest([1, 2], ['a', 'b', 'c'], fillvalue=0):
    print(f"  {item}")

# ============================================================================
# SECTION 5: FUNCTOOLS.REDUCE
# ============================================================================
print("\n" + "="*60)
print("FUNCTOOLS.REDUCE")
print("="*60)

from functools import reduce

# Sum with reduce
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda x, y: x + y, numbers)
print(f"Sum of {numbers}: {total}")

# Product
product = reduce(lambda x, y: x * y, numbers)
print(f"Product of {numbers}: {product}")

# Max
maximum = reduce(lambda x, y: x if x > y else y, numbers)
print(f"Max of {numbers}: {maximum}")

# Concatenate strings
words = ['Hello', ' ', 'World', '!']
sentence = reduce(lambda x, y: x + y, words)
print(f"Concatenated: {sentence}")

# With initial value
result = reduce(lambda x, y: x + y, [1, 2, 3], 10)
print(f"Sum with initial 10: {result}")

# ============================================================================
# SECTION 6: FUNCTOOLS.PARTIAL
# ============================================================================
print("\n" + "="*60)
print("FUNCTOOLS.PARTIAL")
print("="*60)

from functools import partial

# Create specialized function
def power(base, exponent):
    return base ** exponent

# Partial application
square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print(f"square(5) = {square(5)}")
print(f"cube(3) = {cube(3)}")

# Partial with multiple args
def greet(greeting, name, punctuation='!'):
    return f"{greeting}, {name}{punctuation}"

say_hello = partial(greet, "Hello")
print(f"\n{say_hello('Alice')}")
print(f"{say_hello('Bob', punctuation='.')}")

# ============================================================================
# SECTION 7: FUNCTOOLS.LRU_CACHE
# ============================================================================
print("\n" + "="*60)
print("FUNCTOOLS.LRU_CACHE")
print("="*60)

from functools import lru_cache

# Memoization for expensive calculations
@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print("Fibonacci with caching:")
for i in range(10):
    print(f"  fib({i}) = {fibonacci(i)}")

# Cache info
print(f"\nCache info: {fibonacci.cache_info()}")

# Limited cache size
@lru_cache(maxsize=3)
def expensive_func(x):
    print(f"  Computing for {x}...")
    return x * x

print("\nCalling with maxsize=3:")
for i in [1, 2, 3, 1, 4, 1]:
    result = expensive_func(i)
    print(f"expensive_func({i}) = {result}")

# ============================================================================
# SECTION 8: FUNCTOOLS.WRAPS
# ============================================================================
print("\n" + "="*60)
print("FUNCTOOLS.WRAPS")
print("="*60)

from functools import wraps

# Decorator with wraps
def my_decorator(func):
    @wraps(func)  # Preserves function metadata
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def greet(name):
    """Greet someone"""
    return f"Hello, {name}!"

result = greet("Alice")
print(f"Result: {result}")
print(f"Function name: {greet.__name__}")
print(f"Function doc: {greet.__doc__}")

# ============================================================================
# SECTION 9: PRACTICAL ITERTOOLS EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL ITERTOOLS EXAMPLES")
print("="*60)

# Example 1: Flatten nested list
nested = [[1, 2], [3, 4], [5, 6]]
flattened = list(itertools.chain.from_iterable(nested))
print(f"Flattened: {flattened}")

# Example 2: Pairwise iteration
def pairwise(iterable):
    """Iterate in pairs: s -> (s0,s1), (s1,s2), (s2, s3), ..."""
    a, b = itertools.tee(iterable)
    next(b, None)
    return zip(a, b)

numbers = [1, 2, 3, 4, 5]
print(f"\nPairwise {numbers}:")
for pair in pairwise(numbers):
    print(f"  {pair}")

# Example 3: Batch iterator
def batch(iterable, n):
    """Batch items into groups of n"""
    it = iter(iterable)
    while True:
        chunk = list(itertools.islice(it, n))
        if not chunk:
            break
        yield chunk

print(f"\nBatches of 3:")
for b in batch(range(10), 3):
    print(f"  {b}")

# Example 4: All combinations of options
colors = ['Red', 'Blue']
sizes = ['S', 'M', 'L']
print(f"\nProduct combinations:")
for combo in itertools.product(colors, sizes):
    print(f"  {combo[0]} {combo[1]}")

# Example 5: Partition by predicate
def partition(pred, iterable):
    """Partition into true and false groups"""
    t1, t2 = itertools.tee(iterable)
    return filter(pred, t1), itertools.filterfalse(pred, t2)

numbers = range(10)
evens, odds = partition(lambda x: x % 2 == 0, numbers)
print(f"\nEvens: {list(evens)}")
odds, _ = partition(lambda x: x % 2 == 0, range(10))
print(f"Odds: {list(itertools.filterfalse(lambda x: x % 2 == 0, range(10)))}")

# ============================================================================
# SECTION 10: PRACTICAL FUNCTOOLS EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL FUNCTOOLS EXAMPLES")
print("="*60)

# Example 1: Compose functions
def compose(*functions):
    """Compose multiple functions"""
    return reduce(lambda f, g: lambda x: f(g(x)), functions, lambda x: x)

add_one = lambda x: x + 1
double = lambda x: x * 2
square = lambda x: x ** 2

composed = compose(square, double, add_one)
print(f"compose(square, double, add_one)(3) = {composed(3)}")

# Example 2: Memoized factorial
@lru_cache(maxsize=None)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

print(f"\nfactorial(10) = {factorial(10)}")
print(f"Cache: {factorial.cache_info()}")

# Example 3: Partial for configuration
def send_email(to, subject, body, from_email='noreply@example.com'):
    return f"From: {from_email}\nTo: {to}\nSubject: {subject}\n\n{body}"

# Create specialized sender
send_notification = partial(send_email, subject="Notification")

email = send_notification(to="user@example.com", body="Your order shipped!")
print(f"\n{email}")

# Example 4: Reduce for data aggregation
transactions = [
    {'amount': 100, 'type': 'credit'},
    {'amount': 50, 'type': 'debit'},
    {'amount': 200, 'type': 'credit'},
    {'amount': 75, 'type': 'debit'}
]

balance = reduce(
    lambda acc, t: acc + t['amount'] if t['type'] == 'credit' else acc - t['amount'],
    transactions,
    0
)
print(f"\nFinal balance: ${balance}")

# Example 5: Custom total ordering
from functools import total_ordering

@total_ordering
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __eq__(self, other):
        return self.age == other.age
    
    def __lt__(self, other):
        return self.age < other.age
    
    def __repr__(self):
        return f"Person({self.name}, {self.age})"

people = [Person("Alice", 25), Person("Bob", 30), Person("Charlie", 20)]
sorted_people = sorted(people)
print(f"\nSorted people: {sorted_people}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. itertools for efficient iteration patterns")
print("2. count, cycle, repeat for infinite sequences")
print("3. permutations, combinations for math operations")
print("4. chain, zip_longest for combining iterables")
print("5. reduce for aggregating sequences")
print("6. partial for specialized functions")
print("7. lru_cache for memoization")
print("8. wraps to preserve function metadata")
print("="*60)
