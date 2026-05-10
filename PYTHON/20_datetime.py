"""
CONCEPT 20: DATE & TIME
========================

Python's datetime module provides classes for working with dates and times.
It's essential for scheduling, logging, time calculations, and more.

KEY POINTS TO REMEMBER:
-----------------------
1. datetime module has date, time, datetime, timedelta
2. datetime.now() gets current date/time
3. strftime() formats datetime as string
4. strptime() parses string to datetime
5. timedelta for time differences and arithmetic
6. timezone-aware vs naive datetimes
7. time module for performance measurement
8. dateutil for advanced date handling
"""

# ============================================================================
# SECTION 1: BASIC DATE AND TIME
# ============================================================================
print("="*60)
print("BASIC DATE AND TIME")
print("="*60)

from datetime import datetime, date, time

# Current date and time
now = datetime.now()
print(f"Current datetime: {now}")
print(f"Year: {now.year}")
print(f"Month: {now.month}")
print(f"Day: {now.day}")
print(f"Hour: {now.hour}")
print(f"Minute: {now.minute}")
print(f"Second: {now.second}")

# Today's date
today = date.today()
print(f"\nToday: {today}")
print(f"Weekday: {today.weekday()}")  # 0 = Monday, 6 = Sunday
print(f"Weekday name: {today.strftime('%A')}")

# Create specific date
birthday = date(1990, 5, 15)
print(f"\nBirthday: {birthday}")

# Create specific time
meeting_time = time(14, 30, 0)  # 2:30 PM
print(f"Meeting time: {meeting_time}")

# Create specific datetime
event = datetime(2024, 12, 25, 18, 0, 0)
print(f"Event: {event}")

# ============================================================================
# SECTION 2: FORMATTING DATES AND TIMES
# ============================================================================
print("\n" + "="*60)
print("FORMATTING DATES AND TIMES")
print("="*60)

now = datetime.now()

# strftime() - format datetime as string
print("Different formats:")
print(f"  Default: {now}")
print(f"  %Y-%m-%d: {now.strftime('%Y-%m-%d')}")
print(f"  %m/%d/%Y: {now.strftime('%m/%d/%Y')}")
print(f"  %B %d, %Y: {now.strftime('%B %d, %Y')}")
print(f"  %A, %B %d: {now.strftime('%A, %B %d')}")
print(f"  %I:%M %p: {now.strftime('%I:%M %p')}")
print(f"  %H:%M:%S: {now.strftime('%H:%M:%S')}")

# Common format codes
print("\nFormat codes:")
print("  %Y = 4-digit year (2024)")
print("  %y = 2-digit year (24)")
print("  %m = Month (01-12)")
print("  %B = Full month name (January)")
print("  %b = Short month name (Jan)")
print("  %d = Day (01-31)")
print("  %A = Full weekday (Monday)")
print("  %a = Short weekday (Mon)")
print("  %H = Hour 24h (00-23)")
print("  %I = Hour 12h (01-12)")
print("  %M = Minute (00-59)")
print("  %S = Second (00-59)")
print("  %p = AM/PM")

# ============================================================================
# SECTION 3: PARSING DATES FROM STRINGS
# ============================================================================
print("\n" + "="*60)
print("PARSING DATES FROM STRINGS")
print("="*60)

# strptime() - parse string to datetime
date_string = "2024-01-15"
parsed_date = datetime.strptime(date_string, "%Y-%m-%d")
print(f"Parsed '{date_string}': {parsed_date}")

# Different formats
formats = [
    ("01/15/2024", "%m/%d/%Y"),
    ("January 15, 2024", "%B %d, %Y"),
    ("15-Jan-2024", "%d-%b-%Y"),
    ("2024-01-15 14:30:00", "%Y-%m-%d %H:%M:%S")
]

for date_str, format_str in formats:
    parsed = datetime.strptime(date_str, format_str)
    print(f"  '{date_str}' -> {parsed}")

# ============================================================================
# SECTION 4: TIMEDELTA - TIME DIFFERENCES
# ============================================================================
print("\n" + "="*60)
print("TIMEDELTA - TIME DIFFERENCES")
print("="*60)

from datetime import timedelta

# Create timedelta
one_day = timedelta(days=1)
one_week = timedelta(weeks=1)
two_hours = timedelta(hours=2)
thirty_mins = timedelta(minutes=30)

print(f"One day: {one_day}")
print(f"One week: {one_week}")
print(f"Two hours: {two_hours}")

# Date arithmetic
today = date.today()
tomorrow = today + timedelta(days=1)
yesterday = today - timedelta(days=1)
next_week = today + timedelta(weeks=1)

print(f"\nToday: {today}")
print(f"Tomorrow: {tomorrow}")
print(f"Yesterday: {yesterday}")
print(f"Next week: {next_week}")

# Calculate age
birth_date = date(1990, 5, 15)
age_timedelta = today - birth_date
age_years = age_timedelta.days // 365
print(f"\nBorn: {birth_date}")
print(f"Age: {age_years} years ({age_timedelta.days} days)")

# ============================================================================
# SECTION 5: TIME DIFFERENCES BETWEEN DATETIMES
# ============================================================================
print("\n" + "="*60)
print("TIME DIFFERENCES")
print("="*60)

start = datetime(2024, 1, 1, 9, 0, 0)
end = datetime(2024, 1, 1, 17, 30, 0)

duration = end - start
print(f"Start: {start}")
print(f"End: {end}")
print(f"Duration: {duration}")
print(f"Total seconds: {duration.total_seconds()}")
print(f"Hours: {duration.total_seconds() / 3600}")

# Time until event
event = datetime(2024, 12, 25, 0, 0, 0)
now = datetime.now()
time_until = event - now
days_until = time_until.days

print(f"\nDays until Christmas: {days_until}")

# ============================================================================
# SECTION 6: WORKING WITH TIME MODULE
# ============================================================================
print("\n" + "="*60)
print("TIME MODULE")
print("="*60)

import time

# Current timestamp
timestamp = time.time()
print(f"Current timestamp: {timestamp}")

# Sleep
print("Sleeping for 1 second...")
time.sleep(1)
print("Done!")

# Measure execution time
start_time = time.time()
# Some operation
sum([i**2 for i in range(100000)])
end_time = time.time()
execution_time = end_time - start_time
print(f"Execution time: {execution_time:.4f} seconds")

# ============================================================================
# SECTION 7: TIMEZONE-AWARE DATETIMES
# ============================================================================
print("\n" + "="*60)
print("TIMEZONE-AWARE DATETIMES")
print("="*60)

from datetime import timezone, tzinfo

# UTC time
utc_now = datetime.now(timezone.utc)
print(f"UTC time: {utc_now}")

# Naive vs aware
naive = datetime.now()
aware = datetime.now(timezone.utc)
print(f"\nNaive: {naive}")
print(f"Aware: {aware}")
print(f"Naive has timezone: {naive.tzinfo is not None}")
print(f"Aware has timezone: {aware.tzinfo is not None}")

# ============================================================================
# SECTION 8: COMPARING DATES
# ============================================================================
print("\n" + "="*60)
print("COMPARING DATES")
print("="*60)

date1 = date(2024, 1, 15)
date2 = date(2024, 3, 20)

print(f"Date 1: {date1}")
print(f"Date 2: {date2}")
print(f"date1 < date2: {date1 < date2}")
print(f"date1 > date2: {date1 > date2}")
print(f"date1 == date2: {date1 == date2}")

# Check if date is in range
today = date.today()
start_date = date(2024, 1, 1)
end_date = date(2024, 12, 31)

is_in_year = start_date <= today <= end_date
print(f"\nToday is in 2024: {is_in_year}")

# ============================================================================
# SECTION 9: CALENDAR OPERATIONS
# ============================================================================
print("\n" + "="*60)
print("CALENDAR OPERATIONS")
print("="*60)

import calendar

# Is leap year?
year = 2024
print(f"Is {year} a leap year? {calendar.isleap(year)}")

# Days in month
print(f"Days in February {year}: {calendar.monthrange(year, 2)[1]}")

# Month calendar
print(f"\nCalendar for January {year}:")
print(calendar.month(year, 1))

# ============================================================================
# SECTION 10: PRACTICAL EXAMPLES
# ============================================================================
print("\n" + "="*60)
print("PRACTICAL EXAMPLES")
print("="*60)

# Example 1: Age calculator
def calculate_age(birth_date):
    today = date.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    return age

birth = date(1990, 5, 15)
age = calculate_age(birth)
print(f"Birth date: {birth}")
print(f"Age: {age} years")

# Example 2: Business days calculator
def add_business_days(start_date, days):
    current = start_date
    added = 0
    while added < days:
        current += timedelta(days=1)
        if current.weekday() < 5:  # Monday-Friday
            added += 1
    return current

start = date.today()
result = add_business_days(start, 10)
print(f"\n10 business days from {start}: {result}")

# Example 3: Time remaining
def time_remaining(deadline):
    now = datetime.now()
    remaining = deadline - now
    days = remaining.days
    hours = remaining.seconds // 3600
    minutes = (remaining.seconds % 3600) // 60
    return f"{days} days, {hours} hours, {minutes} minutes"

deadline = datetime(2024, 12, 31, 23, 59, 59)
print(f"\nTime until deadline: {time_remaining(deadline)}")

# Example 4: Format duration
def format_duration(seconds):
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return f"{int(hours):02d}:{int(minutes):02d}:{int(secs):02d}"

print(f"\n3725 seconds = {format_duration(3725)}")

# Example 5: Meeting scheduler
def schedule_meeting(start_time, duration_minutes):
    end_time = start_time + timedelta(minutes=duration_minutes)
    return end_time

meeting_start = datetime(2024, 1, 15, 14, 0, 0)
meeting_end = schedule_meeting(meeting_start, 90)
print(f"\nMeeting: {meeting_start.strftime('%I:%M %p')} - {meeting_end.strftime('%I:%M %p')}")

# Example 6: Log timestamp
def log_message(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"[{timestamp}] {message}"

print(f"\n{log_message('Application started')}")
print(log_message('Processing data'))

# Example 7: Date range generator
def date_range(start, end):
    current = start
    while current <= end:
        yield current
        current += timedelta(days=1)

start = date(2024, 1, 1)
end = date(2024, 1, 7)
print("\nFirst week of 2024:")
for d in date_range(start, end):
    print(f"  {d.strftime('%A, %B %d')}")

# Example 8: Parse relative dates
def parse_relative_date(text):
    today = date.today()
    if text.lower() == "today":
        return today
    elif text.lower() == "tomorrow":
        return today + timedelta(days=1)
    elif text.lower() == "yesterday":
        return today - timedelta(days=1)
    return None

print(f"\nToday: {parse_relative_date('today')}")
print(f"Tomorrow: {parse_relative_date('tomorrow')}")

print("\n" + "="*60)
print("KEY TAKEAWAYS:")
print("="*60)
print("1. datetime.now() for current date/time")
print("2. strftime() formats dates as strings")
print("3. strptime() parses strings to dates")
print("4. timedelta for date arithmetic")
print("5. date.today() for current date")
print("6. Compare dates with <, >, ==")
print("7. Use timezone-aware datetimes when needed")
print("8. time.sleep() and time.time() for timing")
print("="*60)
