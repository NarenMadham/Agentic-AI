"""
CONCEPT 10: SETS
================

Sets are unordered collections of unique elements. They are optimized
for membership testing and eliminating duplicates.

KEY POINTS TO REMEMBER:
-----------------------
1. Sets contain UNIQUE elements only (no duplicates)
2. Sets are UNORDERED - no indexing or slicing
3. Sets are MUTABLE - can add/remove elements
4. Set elements must be IMMUTABLE (hashable)
5. Use {} or set() to create
6. Fast membership testing - O(1) average
7. Support mathematical set operations
8. frozenset() creates immutable sets
"""

# ============================================================================
# SECTION 1: CREATING SETS
# ============================================================================
print("="*60)
print("CREATING SETS")
print("="*60)

# Empty set (must use set(), not {})
empty = set()
# empty = {}  # This creates a dict, not a set!

# Set with values
numbers = {1, 2, 3, 4, 5}
fruits = {"apple", "banana", "orange"}
mixed = {1, "hello", 3.14, True}

print(f"Numbers: {numbers}")
print(f"Fruits: {fruits}")
print(f"Mixed: {mixed}")

# Set from list (removes duplicates!)
list_with_dupes = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique = set(list_with_dupes)
print(f"List: {list_with_dupes}")
print(f"Set (unique): {unique}")

# Set from string (unique characters)
letters = set("hello")
print(f"Unique letters in 'hello': {letters}")

# ============================================================================
# SECTION 2: ADDING ELEMENTS
# ============================================================================
print("\n" + "="*60)
print("ADDING ELEMENTS")
print("="*60)

fruits = {"apple", "banana"}
print(f"Original: {fruits}")

# add() - add single element
fruits.add("orange")
print(f"After add('orange'): {fruits}")

# Adding duplicate has no effect
fruits.add("apple")
print(f"After add('apple') again: {fruits}")

# update() - add multiple elements
fruits.update(["grape", "mango", "kiwi"])
print(f"After update: {fruits}")

# Update with another set
more_fruits = {"pear", "peach"}
fruits.update(more_fruits)
print(f"After update with set: {fruits}")

# ============================================================================
# SECTION 3: REMOVING ELEMENTS
# ============================================================================
print("\n" + "="*60)
print("REMOVING ELEMENTS")
print("="*60)

fruits = {"apple", "banana", "orange", "grape", "mango"}
print(f"Original: {fruits}")

# remove() - remove element (raises error if not found)
fruits.remove("banana")
print(f"After remove('banana'): {fruits}")

# fruits.remove("kiwi")  # Would raise KeyError!

# discard() - remove element (no error if not found)
fruits.discard("orange")
fruits.discard("kiwi")  # No error!
print(f"After discard: {fruits}")

# pop() - remove and return arbitrary element
item = fruits.pop()
print(f"Popped: {item}")
print(f"After pop: {fruits}")

# clear() - remove all elements
fruits_copy = fruits.copy()
fruits_copy.clear()
print(f"After clear: {fruits_copy}")

# ============================================================================
# SECTION 4: SET OPERATIONS
# ============================================================================
print("\n" + "="*60)
print("SET OPERATIONS")
print("="*60)

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print(f"Set A: {A}")
print(f"Set B: {B}")

# Union - all elements from both sets
union1 = A | B
union2 = A.union(B)
print(f"\nUnion (A | B): {union1}")
print(f"Union (A.union(B)): {union2}")

# Intersection - elements in both sets
intersection1 = A & B
intersection2 = A.intersection(B)
print(f"\nIntersection (A & B): {intersection1}")
print(f"Intersection (A.intersection(B)): {intersection2}")

# Difference - elements in A but not in B
difference1 = A - B
difference2 = A.difference(B)
print(f"\nDifference (A - B): {difference1}")
print(f"Difference (A.difference(B)): {difference2}")

# Symmetric difference - elements in A or B but not both
sym_diff1 = A ^ B
sym_diff2 = A.symmetric_difference(B)
print(f"\nSymmetric diff (A ^ B): {sym_diff1}")
print(f"Symmetric diff (A.symmetric_difference(B)): {sym_diff2}")

# ============================================================================
# SECTION 5: SET COMPARISONS
# ============================================================================
print("\n" + "="*60)
print("SET COMPARISONS")
print("="*60)

A = {1, 2, 3}
B = {1, 2, 3, 4, 5}
C = {1, 2, 3}

# Subset - all elements of A are in B
print(f"A: {A}")
print(f"B: {B}")
print(f"C: {C}")
print(f"\nA is subset of B: {A.issubset(B)}")
print(f"A <= B: {A <= B}")

# Proper subset - subset but not equal
print(f"A is proper subset of B: {A < B}")

# Superset - A contains all elements of B
print(f"\nB is superset of A: {B.issuperset(A)}")
print(f"B >= A: {B >= A}")

# Equality
print(f"\nA == C: {A == C}")
print(f"A == B: {A == B}")

# Disjoint - no common elements
D = {6, 7, 8}
print(f"\nD: {D}")
print(f"A and D are disjoint: {A.isdisjoint(D)}")
print(f"A and B are disjoint: {A.isdisjoint(B)}")

# ============================================================================
# SECTION 6: SET COMPREHENSIONS
# ============================================================================
print("\n" + "="*60)
print("SET COMPREHENSIONS")
print("="*60)

# Basic comprehension
squares = {x**2 for x in range(1, 6)}
print(f"Squares: {squares}")

# With condition
evens = {x for x in range(1, 11) if x % 2 == 0}
print(f"Even numbers: {evens}")

# From string
vowels_in_text = {char.lower() for char in "Hello World" if char.lower() in "aeiou"}
print(f"Vowels in 'Hello World': {vowels_in_text}")

# Length of words
words = ["apple", "banana", "orange", "grape"]
lengths = {len(word) for word in words}
print(f"Unique word lengths: {lengths}")

# ============================================================================
# SECTION 7: FROZEN SETS
# ============================================================================
print("\n" + "="*60)
print("FROZEN SETS (IMMUTABLE)")
print("="*60)

# frozenset is immutable
frozen = frozenset([1, 2, 3, 4, 5])
print(f"Frozen set: {frozen}")

# Can't modify frozen sets
# frozen.add(6)  # Would raise AttributeError!

# Can use as dictionary keys (unlike regular sets)
sets_as_keys = {
    frozenset([1, 2]): "one-two",
    frozenset([3, 4]): "three-four"
}
print(f"Dict with frozenset keys: {sets_as_keys}")

# Frozen sets support set operations
frozen2 = frozenset([4, 5, 6])
print(f"Union of frozen sets: {frozen | frozen2}")

# ============================================================================
# SECTION 8: MEMBERSHIP TESTING
# ============================================================================
print("\n" + "="*60)
print("MEMBERSHIP TESTING")
print("="*60)

fruits = {"apple", "banana", "orange", "grape"}

# Very fast lookup (O(1) average)
print(f"Fruits: {fruits}")
print(f"'apple' in fruits: {'apple' in fruits}")
print(f"'kiwi' in fruits: {'kiwi' in fruits}")
print(f"'banana' not in fruits: {'banana' not in fruits}")

# Compare with list (slower for large collections)
import time

large_set = set(range(100000))
large_list = list(range(100000))

# Set lookup
start = time.time()
result = 99999 in large_set
set_time = time.time() - start

# List lookup
start = time.time()
result = 99999 in large_list
list_time = time.time() - start

print(f"\nLookup in set of 100k items: {set_time:.6f}s")
print(f"Lookup in list of 100k items: {list_time:.6f}s")
print(f"Set is {list_time/set_time:.0f}x faster!")

# ============================================================================
# SECTION 9: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Remove duplicates
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5]
unique_numbers = list(set(numbers))
print(f"Original: {numbers}")
print(f"Unique: {unique_numbers}")

# Example 2: Find common friends
alice_friends = {"Bob", "Charlie", "Diana", "Eve"}
bob_friends = {"Alice", "Charlie", "Frank", "Grace"}

mutual = alice_friends & bob_friends
print(f"\nAlice's friends: {alice_friends}")
print(f"Bob's friends: {bob_friends}")
print(f"Mutual friends: {mutual}")

# Example 3: Unique visitors
monday_visitors = {"Alice", "Bob", "Charlie", "Diana"}
tuesday_visitors = {"Bob", "Diana", "Eve", "Frank"}

# All unique visitors
all_visitors = monday_visitors | tuesday_visitors
print(f"\nMonday: {monday_visitors}")
print(f"Tuesday: {tuesday_visitors}")
print(f"All unique visitors: {all_visitors}")

# Visitors both days
both_days = monday_visitors & tuesday_visitors
print(f"Visited both days: {both_days}")

# Visitors only Monday
only_monday = monday_visitors - tuesday_visitors
print(f"Only Monday: {only_monday}")

# Example 4: Tag management
post1_tags = {"python", "programming", "tutorial"}
post2_tags = {"python", "data", "science"}
post3_tags = {"javascript", "web", "tutorial"}

# All tags
all_tags = post1_tags | post2_tags | post3_tags
print(f"\nAll tags: {all_tags}")

# Common tags
common = post1_tags & post2_tags & post3_tags
print(f"Tags in all posts: {common}")

# Example 5: Validate unique IDs
submitted_ids = [101, 102, 103, 102, 104, 103, 105]
unique_ids = set(submitted_ids)

if len(submitted_ids) != len(unique_ids):
    duplicates = len(submitted_ids) - len(unique_ids)
    print(f"\n⚠ Warning: {duplicates} duplicate ID(s) found!")
    print(f"Submitted: {submitted_ids}")
    print(f"Unique: {unique_ids}")

# Example 6: Permission system
admin_permissions = {"read", "write", "delete", "manage_users"}
user_permissions = {"read", "write"}

# Check if user can delete
can_delete = "delete" in user_permissions
print(f"\nUser can delete: {can_delete}")

# Grant additional permissions
user_permissions.update(["delete"])
print(f"Updated permissions: {user_permissions}")

# Check if user has all admin permissions
is_admin = user_permissions >= admin_permissions
print(f"User is admin: {is_admin}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Sets store unique elements only")
print("2. No indexing - sets are unordered")
print("3. Fast membership testing O(1)")
print("4. Set operations: union, intersection, difference")
print("5. Great for removing duplicates")
print("6. Use frozenset for immutable sets")
print("7. Elements must be hashable (immutable)")
print("="*60)
