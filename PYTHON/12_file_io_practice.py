"""
PRACTICE CHALLENGE: FILE I/O
=============================

TASK: Master File Operations

Practice reading, writing, and manipulating files.

REQUIREMENTS:
-------------

Part 1: Basic File Writing
- Create file "notes.txt"
- Write 5 lines of text
- Close the file
- Append 2 more lines
- Read and print all contents

Part 2: Reading File Methods
Create file "data.txt" with sample content, then:
- Read entire file with read()
- Read line by line with readline()
- Read all lines into list with readlines()
- Iterate over file and print with line numbers

Part 3: File Statistics
Given a text file:
- Count total lines
- Count total words
- Count total characters
- Find longest line
- Find most common word
- Calculate average words per line

Part 4: CSV Operations
Create "students.csv":
Name,Grade,Score
Alice,A,95
Bob,B,85
Charlie,A,92

Tasks:
- Read CSV and print each student
- Calculate average score
- Find student with highest score
- Add new student
- Update a student's grade
- Write results to new CSV

Part 5: JSON Operations
Create student data in JSON:
{
  "students": [
    {"name": "Alice", "age": 20, "grades": [90, 85, 92]},
    {"name": "Bob", "age": 22, "grades": [88, 90, 85]}
  ]
}

Tasks:
- Write to "students.json"
- Read and parse JSON
- Calculate average grade per student
- Add new student
- Save updated data

Part 6: File Searching
Create function search_file(filename, pattern):
- Find all lines containing pattern
- Return list of (line_number, line_text)
- Case-insensitive search option
- Count total matches
- Highlight matched text in output

Part 7: Log File Parser
Create "application.log" with entries:
[INFO] 2024-01-15 10:00:00 - Application started
[ERROR] 2024-01-15 10:05:00 - Database connection failed
[WARNING] 2024-01-15 10:06:00 - High memory usage
[INFO] 2024-01-15 10:10:00 - Processing complete

Parse and:
- Count errors, warnings, info
- Extract all error messages
- Find all entries in specific time range
- Create summary report

Part 8: File Backup System
Create backup functions:
- backup_file(filename): Create timestamped backup
- restore_backup(backup_file, original_name): Restore from backup
- list_backups(filename): List all backups for a file
- cleanup_old_backups(filename, keep_count): Keep only N recent backups

Part 9: Configuration File
Create INI-style config file:
[Database]
host = localhost
port = 5432
name = mydb

[Server]
host = 0.0.0.0
port = 8000
debug = true

Tasks:
- Read configuration
- Parse into nested dictionary
- Update a value
- Write back to file
- Validate required fields

Part 10: File Comparison
Create function compare_files(file1, file2):
- Line-by-line comparison
- Report differences
- Calculate similarity percentage
- Show which lines are different
- Option to generate diff report

BONUS CHALLENGES:
-----------------

Bonus 1: Word Frequency Counter
- Read text file
- Count frequency of each word
- Ignore case and punctuation
- Sort by frequency (most common first)
- Write top 10 to output file

Bonus 2: CSV to JSON Converter
Create converter:
- Read CSV file
- Convert to JSON format
- Handle different data types
- Preserve structure
- Write to JSON file

Bonus 3: Large File Processor
Process large file (simulate with generator):
- Read file in chunks
- Count lines without loading all into memory
- Find specific patterns
- Write filtered results to new file
- Show progress percentage

HINTS:
------
1. Always use 'with' statement
2. Handle FileNotFoundError
3. Use pathlib for paths
4. csv and json modules simplify work
5. Test with small files first
"""

# YOUR CODE HERE

# Part 1: Basic File Writing
print("="*60)
print("PART 1: BASIC FILE WRITING")
print("="*60)

# TODO: Implement file writing

# Continue with remaining parts...

# Clean up created files at the end
import os
files_to_cleanup = [
    "notes.txt", "data.txt", "students.csv", "students.json",
    "application.log", "config.ini"
]

print("\n" + "="*60)
print("CLEANUP")
print("="*60)
# Uncomment to clean up:
# for file in files_to_cleanup:
#     if os.path.exists(file):
#         os.remove(file)
#         print(f"Removed {file}")
