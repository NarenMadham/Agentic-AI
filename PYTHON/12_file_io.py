"""
CONCEPT 12: FILE INPUT/OUTPUT (I/O)
====================================

Working with files is essential for reading data, writing logs, saving
configurations, and persisting data. Python provides powerful and easy
file handling capabilities.

KEY POINTS TO REMEMBER:
-----------------------
1. Use open() to open files
2. Always close files after use (or use 'with' statement)
3. File modes: 'r' (read), 'w' (write), 'a' (append), 'x' (create)
4. Binary mode: add 'b' (e.g., 'rb', 'wb')
5. Text mode is default
6. 'with' statement automatically closes files
7. Use pathlib for modern path handling
8. Handle file operations in try-except for safety
"""

# ============================================================================
# SECTION 1: OPENING AND CLOSING FILES
# ============================================================================
print("="*60)
print("OPENING AND CLOSING FILES")
print("="*60)

# Manual open and close (NOT recommended)
file = open("example.txt", "w")
file.write("Hello, World!")
file.close()
print("File created with manual close")

# Using 'with' statement (RECOMMENDED - auto closes)
with open("example.txt", "w") as file:
    file.write("Hello, World with 'with' statement!")
print("File created with 'with' statement")
# File is automatically closed here

# ============================================================================
# SECTION 2: FILE MODES
# ============================================================================
print("\n" + "="*60)
print("FILE MODES")
print("="*60)

print("File Modes:")
print("  'r'  - Read (default) - Error if file doesn't exist")
print("  'w'  - Write - Creates new file or overwrites")
print("  'a'  - Append - Creates new file or appends to existing")
print("  'x'  - Exclusive create - Error if file exists")
print("  'r+' - Read and write")
print("  'b'  - Binary mode (e.g., 'rb', 'wb')")
print("  't'  - Text mode (default)")

# ============================================================================
# SECTION 3: WRITING TO FILES
# ============================================================================
print("\n" + "="*60)
print("WRITING TO FILES")
print("="*60)

# Write mode - overwrites existing file
with open("sample.txt", "w") as file:
    file.write("First line\n")
    file.write("Second line\n")
    file.write("Third line\n")
print("Wrote 3 lines to sample.txt")

# Write multiple lines with writelines()
lines = ["Line 1\n", "Line 2\n", "Line 3\n"]
with open("sample2.txt", "w") as file:
    file.writelines(lines)
print("Wrote lines using writelines()")

# Append mode - adds to existing file
with open("sample.txt", "a") as file:
    file.write("Fourth line (appended)\n")
print("Appended line to sample.txt")

# ============================================================================
# SECTION 4: READING FROM FILES
# ============================================================================
print("\n" + "="*60)
print("READING FROM FILES")
print("="*60)

# read() - read entire file as string
with open("sample.txt", "r") as file:
    content = file.read()
    print("Read entire file:")
    print(content)

# readline() - read one line at a time
print("\nReading line by line:")
with open("sample.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()
    print(f"Line 1: {line1.strip()}")
    print(f"Line 2: {line2.strip()}")

# readlines() - read all lines into list
with open("sample.txt", "r") as file:
    all_lines = file.readlines()
    print(f"\nAll lines as list: {all_lines}")

# Iterate over file (most efficient for large files)
print("\nIterating over file:")
with open("sample.txt", "r") as file:
    for i, line in enumerate(file, 1):
        print(f"  Line {i}: {line.strip()}")

# ============================================================================
# SECTION 5: FILE POSITIONS
# ============================================================================
print("\n" + "="*60)
print("FILE POSITIONS")
print("="*60)

with open("sample.txt", "r") as file:
    # tell() - get current position
    print(f"Initial position: {file.tell()}")
    
    # Read some data
    data = file.read(10)
    print(f"After reading 10 chars: position = {file.tell()}")
    
    # seek() - move to position
    file.seek(0)  # Go to beginning
    print(f"After seek(0): position = {file.tell()}")
    
    first_line = file.readline()
    print(f"First line: {first_line.strip()}")

# ============================================================================
# SECTION 6: WORKING WITH PATHS
# ============================================================================
print("\n" + "="*60)
print("WORKING WITH PATHS")
print("="*60)

from pathlib import Path
import os

# Using pathlib (modern approach)
file_path = Path("sample.txt")
print(f"File exists: {file_path.exists()}")
print(f"Is file: {file_path.is_file()}")
print(f"File name: {file_path.name}")
print(f"File suffix: {file_path.suffix}")
print(f"Absolute path: {file_path.absolute()}")

# Create directory
data_dir = Path("data")
data_dir.mkdir(exist_ok=True)  # exist_ok=True prevents error if exists
print(f"\nCreated directory: {data_dir}")

# File in directory
data_file = data_dir / "test.txt"
data_file.write_text("Hello from pathlib!")
print(f"Created file: {data_file}")

# Using os.path (traditional approach)
print(f"\nos.path.exists('sample.txt'): {os.path.exists('sample.txt')}")
print(f"os.path.isfile('sample.txt'): {os.path.isfile('sample.txt')}")
print(f"os.path.isdir('data'): {os.path.isdir('data')}")

# ============================================================================
# SECTION 7: FILE INFORMATION
# ============================================================================
print("\n" + "="*60)
print("FILE INFORMATION")
print("="*60)

file_path = Path("sample.txt")

# Get file size
size = file_path.stat().st_size
print(f"File size: {size} bytes")

# Get modification time
import time
mtime = file_path.stat().st_mtime
print(f"Modified: {time.ctime(mtime)}")

# List files in directory
print("\nFiles in current directory:")
for item in Path(".").iterdir():
    if item.is_file() and item.suffix == ".txt":
        print(f"  {item.name}")

# ============================================================================
# SECTION 8: READING CSV FILES
# ============================================================================
print("\n" + "="*60)
print("READING CSV FILES")
print("="*60)

# Create sample CSV
csv_content = """Name,Age,City
Alice,25,New York
Bob,30,London
Charlie,35,Paris"""

with open("people.csv", "w") as file:
    file.write(csv_content)

# Read CSV manually
with open("people.csv", "r") as file:
    header = file.readline().strip().split(',')
    print(f"Header: {header}")
    
    for line in file:
        values = line.strip().split(',')
        person = dict(zip(header, values))
        print(f"  {person}")

# Using csv module (better approach)
import csv

print("\nUsing csv module:")
with open("people.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(f"  {row['Name']}: {row['Age']} from {row['City']}")

# Writing CSV
people = [
    {"Name": "Diana", "Age": 28, "City": "Berlin"},
    {"Name": "Eve", "Age": 32, "City": "Tokyo"}
]

with open("people2.csv", "w", newline='') as file:
    writer = csv.DictWriter(file, fieldnames=["Name", "Age", "City"])
    writer.writeheader()
    writer.writerows(people)
print("\nWrote people2.csv")

# ============================================================================
# SECTION 9: READING JSON FILES
# ============================================================================
print("\n" + "="*60)
print("READING JSON FILES")
print("="*60)

import json

# Create sample JSON
data = {
    "name": "Alice",
    "age": 25,
    "skills": ["Python", "JavaScript", "SQL"],
    "active": True
}

# Write JSON
with open("data.json", "w") as file:
    json.dump(data, file, indent=2)
print("Wrote data.json")

# Read JSON
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print(f"Loaded data: {loaded_data}")
    print(f"Name: {loaded_data['name']}")
    print(f"Skills: {loaded_data['skills']}")

# ============================================================================
# SECTION 10: EXCEPTION HANDLING WITH FILES
# ============================================================================
print("\n" + "="*60)
print("EXCEPTION HANDLING")
print("="*60)

# Handle file not found
try:
    with open("nonexistent.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("Error: File not found!")

# Handle permission errors
try:
    with open("protected.txt", "r") as file:
        content = file.read()
except PermissionError:
    print("Error: Permission denied!")
except FileNotFoundError:
    print("Error: File not found!")

# General exception handling
filename = "test.txt"
try:
    with open(filename, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print(f"Creating new file: {filename}")
    with open(filename, "w") as file:
        file.write("New file created!")
except Exception as e:
    print(f"Unexpected error: {e}")

# ============================================================================
# SECTION 11: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Count lines, words, characters
def file_stats(filename):
    with open(filename, "r") as file:
        lines = file.readlines()
        num_lines = len(lines)
        num_words = sum(len(line.split()) for line in lines)
        num_chars = sum(len(line) for line in lines)
    
    return num_lines, num_words, num_chars

lines, words, chars = file_stats("sample.txt")
print(f"sample.txt stats:")
print(f"  Lines: {lines}, Words: {words}, Characters: {chars}")

# Example 2: Search for text in file
def search_in_file(filename, search_term):
    matches = []
    with open(filename, "r") as file:
        for line_num, line in enumerate(file, 1):
            if search_term in line:
                matches.append((line_num, line.strip()))
    return matches

matches = search_in_file("sample.txt", "line")
print(f"\nSearch results for 'line':")
for line_num, line in matches:
    print(f"  Line {line_num}: {line}")

# Example 3: Copy file
def copy_file(source, destination):
    with open(source, "r") as src:
        with open(destination, "w") as dest:
            dest.write(src.read())

copy_file("sample.txt", "sample_copy.txt")
print("\nCopied sample.txt to sample_copy.txt")

# Example 4: Append to log file
def log_message(message):
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("app.log", "a") as file:
        file.write(f"[{timestamp}] {message}\n")

log_message("Application started")
log_message("Processing data...")
log_message("Application finished")
print("\nLogged messages to app.log")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. Always use 'with' statement for automatic closing")
print("2. 'r' = read, 'w' = write (overwrite), 'a' = append")
print("3. Use pathlib for modern path handling")
print("4. Handle exceptions (FileNotFoundError, etc.)")
print("5. csv and json modules for structured data")
print("6. Iterate over files for memory efficiency")
print("7. Use read(), readline(), or readlines() as needed")
print("="*60)
