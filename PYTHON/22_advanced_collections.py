"""
CONCEPT 22: ADVANCED COLLECTIONS
=================================

Python's collections module provides specialized container datatypes
beyond the built-in list, dict, tuple, and set.

KEY POINTS TO REMEMBER:
-----------------------
1. Counter for counting elements
2. defaultdict for dictionaries with default values
3. OrderedDict maintains insertion order (< Python 3.7)
4. namedtuple creates simple classes
5. deque for efficient append/pop from both ends
6. ChainMap combines multiple dictionaries
7. Choose right data structure for the job
8. Many collections are more efficient than basic types
"""

# ============================================================================
# SECTION 1: COUNTER - COUNTING ELEMENTS
# ============================================================================
print("="*60)
print("COUNTER - COUNTING ELEMENTS")
print("="*60)

from collections import Counter

# Count elements in list
fruits = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
fruit_count = Counter(fruits)
print(f"Fruit counts: {fruit_count}")
print(f"Apples: {fruit_count['apple']}")

# Count characters
text = "hello world"
char_count = Counter(text)
print(f"\nCharacter counts: {char_count}")

# Most common elements
print(f"\nMost common fruits:")
for fruit, count in fruit_count.most_common(2):
    print(f"  {fruit}: {count}")

# Count words in text
sentence = "the quick brown fox jumps over the lazy dog"
word_count = Counter(sentence.split())
print(f"\nWord counts: {word_count}")
print(f"Most common word: {word_count.most_common(1)}")

# ============================================================================
# SECTION 2: COUNTER OPERATIONS
# ============================================================================
print("\n" + "="*60)
print("COUNTER OPERATIONS")
print("="*60)

c1 = Counter(['a', 'b', 'c', 'a'])
c2 = Counter(['a', 'd', 'e', 'a'])

print(f"Counter 1: {c1}")
print(f"Counter 2: {c2}")

# Addition
print(f"Addition: {c1 + c2}")

# Subtraction
print(f"Subtraction: {c1 - c2}")

# Intersection (min)
print(f"Intersection: {c1 & c2}")

# Union (max)
print(f"Union: {c1 | c2}")

# Update
c1.update(['a', 'b'])
print(f"After update: {c1}")

# ============================================================================
# SECTION 3: DEFAULTDICT - DEFAULT VALUES
# ============================================================================
print("\n" + "="*60)
print("DEFAULTDICT - DEFAULT VALUES")
print("="*60)

from collections import defaultdict

# Regular dict vs defaultdict
regular_dict = {}
default_dict = defaultdict(int)

# Regular dict requires key check
try:
    print(regular_dict['missing_key'])
except KeyError:
    print("Regular dict: KeyError on missing key")

# defaultdict provides default value
print(f"defaultdict: {default_dict['missing_key']}")  # Returns 0

# Different default types
int_dict = defaultdict(int)  # Default: 0
list_dict = defaultdict(list)  # Default: []
set_dict = defaultdict(set)  # Default: set()

# Group items by key
items = [('fruit', 'apple'), ('vegetable', 'carrot'),
         ('fruit', 'banana'), ('vegetable', 'spinach')]

grouped = defaultdict(list)
for category, item in items:
    grouped[category].append(item)

print(f"\nGrouped items: {dict(grouped)}")

# Count with defaultdict
words = ['apple', 'banana', 'apple', 'cherry']
word_counts = defaultdict(int)
for word in words:
    word_counts[word] += 1

print(f"Word counts: {dict(word_counts)}")

# ============================================================================
# SECTION 4: NAMEDTUPLE - SIMPLE CLASSES
# ============================================================================
print("\n" + "="*60)
print("NAMEDTUPLE - SIMPLE CLASSES")
print("="*60)

from collections import namedtuple

# Define namedtuple
Point = namedtuple('Point', ['x', 'y'])
Person = namedtuple('Person', ['name', 'age', 'city'])

# Create instances
p1 = Point(10, 20)
p2 = Point(x=30, y=40)

print(f"Point 1: {p1}")
print(f"Point 1 x: {p1.x}, y: {p1.y}")
print(f"Point 2: {p2}")

# Create person
person = Person('Alice', 25, 'New York')
print(f"\nPerson: {person}")
print(f"Name: {person.name}")
print(f"Age: {person.age}")

# Access by index (like tuple)
print(f"First field: {person[0]}")

# Convert to dict
print(f"As dict: {person._asdict()}")

# Replace values (returns new instance)
older_person = person._replace(age=26)
print(f"Older person: {older_person}")

# ============================================================================
# SECTION 5: DEQUE - DOUBLE-ENDED QUEUE
# ============================================================================
print("\n" + "="*60)
print("DEQUE - DOUBLE-ENDED QUEUE")
print("="*60)

from collections import deque

# Create deque
dq = deque([1, 2, 3])
print(f"Deque: {dq}")

# Append to right
dq.append(4)
print(f"After append(4): {dq}")

# Append to left
dq.appendleft(0)
print(f"After appendleft(0): {dq}")

# Pop from right
right_item = dq.pop()
print(f"Popped from right: {right_item}, deque: {dq}")

# Pop from left
left_item = dq.popleft()
print(f"Popped from left: {left_item}, deque: {dq}")

# Rotate
dq.rotate(1)  # Rotate right
print(f"After rotate(1): {dq}")

dq.rotate(-1)  # Rotate left
print(f"After rotate(-1): {dq}")

# Max length deque (circular buffer)
circular = deque(maxlen=3)
for i in range(5):
    circular.append(i)
    print(f"Added {i}: {circular}")

# ============================================================================
# SECTION 6: CHAINMAP - COMBINE DICTIONARIES
# ============================================================================
print("\n" + "="*60)
print("CHAINMAP - COMBINE DICTIONARIES")
print("="*60)

from collections import ChainMap

# Multiple dictionaries
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
dict3 = {'c': 5, 'd': 6}

# Chain them
chain = ChainMap(dict1, dict2, dict3)
print(f"ChainMap: {chain}")

# Lookup (searches in order)
print(f"\nLookup 'a': {chain['a']}")  # From dict1
print(f"Lookup 'b': {chain['b']}")  # From dict1 (first occurrence)
print(f"Lookup 'c': {chain['c']}")  # From dict2 (first occurrence)

# All maps
print(f"\nAll maps: {chain.maps}")

# Add new map at front
dict4 = {'a': 10}
chain = chain.new_child(dict4)
print(f"\nAfter new_child: {chain['a']}")  # Returns 10

# ============================================================================
# SECTION 7: ORDEREDDICT - MAINTAIN ORDER
# ============================================================================
print("\n" + "="*60)
print("ORDEREDDICT - MAINTAIN ORDER")
print("="*60)

from collections import OrderedDict

# Note: In Python 3.7+, regular dicts maintain insertion order
# OrderedDict has additional features

od = OrderedDict()
od['first'] = 1
od['second'] = 2
od['third'] = 3

print(f"OrderedDict: {od}")

# Move to end
od.move_to_end('first')
print(f"After move_to_end('first'): {od}")

# Move to beginning
od.move_to_end('third', last=False)
print(f"After move_to_end('third', last=False): {od}")

# Pop last item
last_key, last_value = od.popitem(last=True)
print(f"Popped: {last_key}={last_value}, remaining: {od}")

# ============================================================================
# SECTION 8: PRACTICAL EXAMPLES - COUNTER
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES - COUNTER")
print("="*60)

# Example 1: Find most common words
text = """
Python is great. Python is powerful.
Python is easy to learn. Learn Python today!
"""

words = text.lower().split()
word_counter = Counter(words)
print("Top 3 words:")
for word, count in word_counter.most_common(3):
    print(f"  {word}: {count}")

# Example 2: Analyze character frequency
def analyze_password(password):
    """Analyze password character distribution"""
    counter = Counter(password)
    return {
        'total': len(password),
        'unique': len(counter),
        'most_common': counter.most_common(1)[0],
        'distribution': dict(counter)
    }

analysis = analyze_password("password123")
print(f"\nPassword analysis: {analysis}")

# ============================================================================
# SECTION 9: PRACTICAL EXAMPLES - DEFAULTDICT
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES - DEFAULTDICT")
print("="*60)

# Example 1: Group students by grade
students = [
    ('Alice', 'A'),
    ('Bob', 'B'),
    ('Charlie', 'A'),
    ('David', 'C'),
    ('Eve', 'B')
]

grade_groups = defaultdict(list)
for name, grade in students:
    grade_groups[grade].append(name)

print("Students by grade:")
for grade, names in sorted(grade_groups.items()):
    print(f"  Grade {grade}: {names}")

# Example 2: Build graph (adjacency list)
edges = [
    ('A', 'B'),
    ('A', 'C'),
    ('B', 'C'),
    ('C', 'D')
]

graph = defaultdict(list)
for src, dst in edges:
    graph[src].append(dst)

print(f"\nGraph: {dict(graph)}")

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES - DEQUE
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES - DEQUE")
print("="*60)

# Example 1: Sliding window
def sliding_window_max(nums, k):
    """Get max in sliding window of size k"""
    window = deque()
    result = []
    
    for i, num in enumerate(nums):
        # Add to window
        if i >= k:
            window.popleft()
        window.append(num)
        
        # Record max
        if i >= k - 1:
            result.append(max(window))
    
    return result

nums = [1, 3, 2, 5, 8, 7, 6]
k = 3
print(f"Numbers: {nums}")
print(f"Sliding window max (k={k}): {sliding_window_max(nums, k)}")

# Example 2: Recent history
class RecentHistory:
    """Keep recent N items"""
    
    def __init__(self, maxsize=5):
        self.history = deque(maxlen=maxsize)
    
    def add(self, item):
        self.history.append(item)
    
    def get_history(self):
        return list(self.history)

history = RecentHistory(maxsize=3)
for i in range(5):
    history.add(f"item{i}")
    print(f"Added item{i}: {history.get_history()}")

# Example 3: Palindrome checker using deque
def is_palindrome(text):
    """Check if text is palindrome"""
    dq = deque(text.lower().replace(' ', ''))
    
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True

test_words = ['radar', 'hello', 'level', 'python']
print("\nPalindrome check:")
for word in test_words:
    print(f"  {word}: {is_palindrome(word)}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Counter: Count elements easily")
print("2. defaultdict: No KeyError, automatic defaults")
print("3. namedtuple: Lightweight classes with named fields")
print("4. deque: Fast append/pop from both ends")
print("5. ChainMap: Combine multiple dicts")
print("6. OrderedDict: Extra ordering methods")
print("7. Choose specialized collections for efficiency")
print("8. collections module has many useful tools")
print("="*60)
