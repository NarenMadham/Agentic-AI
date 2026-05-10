"""
PRACTICE CHALLENGE: DATE & TIME
================================

TASK: Master Date and Time Operations

Practice working with dates, times, and time calculations.

REQUIREMENTS:
-------------

Part 1: Basic Date Operations
- Get current date and time
- Create specific dates
- Extract year, month, day, hour, minute
- Get day of week
- Check if year is leap year

Part 2: Date Formatting
Format dates in multiple ways:
- YYYY-MM-DD
- MM/DD/YYYY
- Month Day, Year
- Weekday, Month Day
- 12-hour time format
- 24-hour time format

Part 3: Date Parsing
Parse these string formats:
- "2024-01-15"
- "01/15/2024"
- "January 15, 2024"
- "15-Jan-2024"
- "2024-01-15 14:30:00"

Part 4: Age Calculator
Create function calculate_age(birth_date):
- Calculate exact age in years
- Handle leap years correctly
- Show days until next birthday
- Calculate age in months and days

Part 5: Date Arithmetic
Calculate:
- Tomorrow, yesterday
- One week from now
- 30 days ago
- First/last day of current month
- First/last day of current year

Part 6: Time Differences
Calculate duration between:
- Two dates (in days)
- Two times (in hours, minutes)
- Start and end of work day
- Project start to deadline
- Past event to now

Part 7: Business Days
Implement:
- add_business_days(date, days): Skip weekends
- count_business_days(start, end): Count weekdays
- is_business_day(date): Check if weekday
- next_business_day(date): Find next weekday

Part 8: Timezone Handling
Work with timezones:
- Get current UTC time
- Convert local to UTC
- Convert UTC to local
- Handle timezone-aware datetimes
- Calculate time difference across zones

Part 9: Time Measurement
Measure execution time of:
- Function calls
- Code blocks
- Multiple iterations
- Format as human-readable
- Compare performance

Part 10: Real-World Applications
Build:
- Meeting scheduler (with duration)
- Countdown timer (to specific date)
- Time tracking system (start/stop/total)
- Reminder system (check if due)
- Log timestamp generator

BONUS CHALLENGES:
-----------------

Bonus 1: Recurring Events
Create system for:
- Daily events
- Weekly events (specific weekdays)
- Monthly events (specific day)
- Find next occurrence
- Generate series of dates

Bonus 2: Advanced Date Range
Implement:
- date_range(start, end, step) generator
- business_days_range()
- weekends_range()
- Filter by day of week

Bonus 3: Time Zone Converter
Build converter:
- Convert between any timezones
- Show multiple timezones
- Handle DST (daylight saving time)
- Format for different locales

HINTS:
------
1. Use datetime.now() for current time
2. timedelta for date arithmetic
3. strftime() for formatting
4. strptime() for parsing
5. weekday() returns 0-6 (Mon-Sun)
6. Use timezone.utc for UTC
"""

# YOUR CODE HERE

# Part 1: Basic Date Operations
print("="*60)
print("PART 1: BASIC DATE OPERATIONS")
print("="*60)

from datetime import datetime, date, time, timedelta

# TODO: Get current date/time and extract components

# Part 2: Date Formatting
print("\n" + "="*60)
print("PART 2: DATE FORMATTING")
print("="*60)

# TODO: Format dates in different ways

# Part 3: Date Parsing
print("\n" + "="*60)
print("PART 3: DATE PARSING")
print("="*60)

def parse_date(date_string, format_string):
    """Parse date string with given format"""
    # TODO: Implement
    pass

# Continue with remaining parts...

# Part 4: Age Calculator
def calculate_age(birth_date):
    """Calculate age from birth date"""
    # TODO: Implement
    pass

# Part 5: Date Arithmetic
def get_tomorrow():
    # TODO: Implement
    pass

# Part 7: Business Days
def add_business_days(start_date, days):
    """Add business days (skip weekends)"""
    # TODO: Implement
    pass

def count_business_days(start_date, end_date):
    """Count business days between dates"""
    # TODO: Implement
    pass
