"""
PRACTICE CHALLENGE: CONTROL FLOW
=================================

TASK: Create a "Student Grade & Eligibility Checker"

You will write a program that:
1. Evaluates student scores and assigns grades
2. Checks eligibility for various programs
3. Provides personalized recommendations

REQUIREMENTS:
-------------

Part 1: Grade Calculator
- Ask for a score (0-100)
- Assign letter grades:
  * 90-100: A
  * 80-89: B
  * 70-79: C
  * 60-69: D
  * Below 60: F
- Add +/- modifiers:
  * Top 3 of range gets +
  * Bottom 3 of range gets -
  * Example: 87 = B+, 80 = B-, 85 = B

Part 2: Scholarship Eligibility
- Check if student qualifies for scholarship based on:
  * GPA >= 3.5
  * Community service hours >= 50
  * Extracurricular activities (True/False)
- Full scholarship: All three criteria met
- Partial scholarship: GPA >= 3.5 AND (service OR activities)
- No scholarship: Does not meet criteria
- Print the scholarship status with explanation

Part 3: Course Prerequisites Checker
- Student wants to enroll in "Advanced Python"
- Prerequisites:
  * Completed "Intro to Python" (True/False)
  * Score in Intro >= 70
  * Programming experience in years >= 1 OR completed "Data Structures"
- Print whether student can enroll and which prerequisites are missing

Part 4: Age-Based Access Control
- Create an access control system for a website
- Age groups:
  * Under 13: Restricted access
  * 13-17: Teen access (with parental consent required)
  * 18-64: Full access
  * 65+: Senior access (with special features)
- Check if has_parental_consent for teens
- Print appropriate message for each category

Part 5: Login System
- Create a simple login validator
- Check username and password
- Rules:
  * Username must not be empty
  * Password must be at least 8 characters
  * Password must not be "password" or "12345678"
  * Track login attempts (max 3)
- Print success or specific error messages

Part 6: Discount Calculator
- Calculate final price based on multiple factors:
  * Regular price: $100
  * Loyalty member: 10% discount
  * First purchase: Additional 5% discount
  * Purchase amount > $150: Additional 5% discount
  * Holiday season: Additional 10% discount
- Show breakdown of all discounts applied
- Print original price, total discount %, and final price

Part 7: Temperature Advisory System
- Given temperature in Celsius
- Provide clothing recommendations:
  * Below 0: "Heavy winter coat, gloves, hat"
  * 0-10: "Warm jacket, scarf"
  * 10-20: "Light jacket or sweater"
  * 20-30: "T-shirt and pants"
  * Above 30: "Light clothing, stay hydrated"
- If it's raining: Add "and bring an umbrella"
- If it's windy (wind_speed > 20): Add "and wear windproof layers"

Part 8: Voting Eligibility (Complex Logic)
- Check if person can vote based on:
  * Age >= 18
  * Is a citizen (True/False)
  * Not a convicted felon OR felon rights restored (True/False)
  * Registered to voter (True/False)
- Provide specific feedback on what's preventing voting if not eligible

BONUS CHALLENGE:
----------------
Create a "Rock, Paper, Scissors" game:
- Player chooses: rock, paper, or scissors
- Computer chooses randomly
- Determine winner using if-elif-else logic:
  * Rock beats scissors
  * Scissors beats paper
  * Paper beats rock
  * Same choice = tie
- Print the choices and result

HINTS:
------
1. Use 'and', 'or', 'not' to combine conditions
2. Pay attention to the ORDER of if-elif conditions
3. Use nested if statements for complex logic
4. Test with various input values
5. Use ternary operator for simple assignments
"""

# YOUR CODE HERE
# Start with Part 1 and work through each section

# Part 1: Grade Calculator
print("="*60)
print("PART 1: GRADE CALCULATOR")
print("="*60)

# TODO: Implement grade calculator

# Part 2: Scholarship Eligibility
print("\n" + "="*60)
print("PART 2: SCHOLARSHIP ELIGIBILITY")
print("="*60)

# TODO: Implement scholarship checker

# Part 3: Course Prerequisites
print("\n" + "="*60)
print("PART 3: COURSE PREREQUISITES")
print("="*60)

# TODO: Implement prerequisites checker

# Continue with remaining parts...
