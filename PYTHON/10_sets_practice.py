"""
PRACTICE CHALLENGE: SETS
=========================

TASK: Master Set Operations and Applications

Practice using sets for various scenarios.

REQUIREMENTS:
-------------

Part 1: Set Basics
- Create set with 5 fruits
- Add 2 more fruits
- Try to add duplicate (show it has no effect)
- Remove a fruit using remove()
- Remove a fruit using discard()
- Pop an element
- Check if 'apple' is in set
- Print length of set

Part 2: Remove Duplicates
Given lists:
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]
words = ["hello", "world", "hello", "python", "world", "hello"]
- Convert to sets to get unique elements
- Convert back to sorted lists
- Count how many duplicates were removed
- Preserve original order while removing duplicates

Part 3: Set Operations
Given:
A = {1, 2, 3, 4, 5, 6}
B = {4, 5, 6, 7, 8, 9}
C = {1, 2, 3}

Calculate:
- Union of A and B
- Intersection of A and B
- Difference A - B
- Difference B - A
- Symmetric difference A ^ B
- Is C subset of A?
- Is A superset of C?
- Are A and B disjoint?

Part 4: Student Enrollment
Three classes:
math_students = {"Alice", "Bob", "Charlie", "Diana"}
science_students = {"Bob", "Diana", "Eve", "Frank"}
english_students = {"Alice", "Charlie", "Eve", "Grace"}

Find:
- All students enrolled in any class
- Students in both math and science
- Students only in math
- Students in all three classes
- Students in exactly one class
- Students in math or science but not english

Part 5: Set Comprehensions
Create set comprehensions for:
- Squares of numbers 1-10
- Even numbers from 1-50
- Lengths of words in ["apple", "banana", "kiwi", "orange"]
- First letters of words (capitalized)
- Divisors of 24

Part 6: Data Validation
Given two lists representing:
expected_ids = {101, 102, 103, 104, 105}
received_ids = [101, 102, 102, 103, 106, 107]

Find:
- Duplicate IDs in received
- Missing IDs (expected but not received)
- Extra IDs (received but not expected)
- Valid IDs (both expected and received)
- Print validation report

Part 7: Tag System
Blog posts with tags:
post1 = {"python", "programming", "tutorial"}
post2 = {"python", "data", "science", "tutorial"}
post3 = {"javascript", "web", "programming"}
post4 = {"python", "web", "framework"}

Find:
- All unique tags across all posts
- Tags that appear in all posts
- Tags that appear in only one post
- Posts that have "python" tag (return post numbers)
- Most common tag (appears in most posts)

Part 8: Permission System
Define permission sets:
admin = {"read", "write", "delete", "manage_users", "manage_roles"}
editor = {"read", "write", "delete"}
viewer = {"read"}

Given user_permissions = {"read", "write"}
Check:
- What additional permissions needed for editor?
- What additional permissions needed for admin?
- Can user delete?
- Upgrade user to editor (add missing permissions)
- Print current permissions

Part 9: Set Methods Practice
Create set: {1, 2, 3, 4, 5}
Practice:
- add(6)
- update([7, 8, 9])
- remove(5)
- discard(10)
- pop()
- clear() on a copy
- Test all comparison methods with another set

Part 10: Real-World Application - Social Network
Create friends network:
alice_friends = {"Bob", "Charlie", "Diana"}
bob_friends = {"Alice", "Charlie", "Eve"}
charlie_friends = {"Alice", "Bob", "Frank"}

Functions to implement:
- mutual_friends(person1, person2): Return common friends
- friend_suggestions(person): Return friends of friends who aren't already friends
- total_network(person): Return all people in extended network
- is_connected(person1, person2): Check if they share any friends

BONUS CHALLENGES:
-----------------

Bonus 1: Symmetric Operations
Given multiple sets, find:
- Elements that appear in exactly 2 sets
- Elements that appear in odd number of sets
- Elements unique to each set

Bonus 2: Frozen Set Usage
Create a cache using frozensets as keys:
- Map coordinate pairs to city names
- Map permission sets to role names
- Show why regular sets can't be dict keys

Bonus 3: Set Performance
Compare performance:
- Membership test: set vs list (1000 elements)
- Remove duplicates: set vs manual loop
- Find common elements: set intersection vs nested loops
Time each approach and compare

HINTS:
------
1. Sets automatically remove duplicates
2. Use | for union, & for intersection
3. Use - for difference, ^ for symmetric difference
4. in operator is very fast with sets
5. frozenset for immutable sets
"""

# YOUR CODE HERE

# Part 1: Set Basics
print("="*60)
print("PART 1: SET BASICS")
print("="*60)

# TODO: Implement set basics

# Continue with remaining parts...
