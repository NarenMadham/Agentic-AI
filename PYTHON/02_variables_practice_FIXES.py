"""
PRACTICE CHALLENGE - Concept 2: Variables in Python

YOUR TASK:
Create a program that simulates a simple shopping cart system using variables.

Requirements:
1. Create variables for a product:
   - product_name (string) - name of a product
   - price (float) - price of the product
   - quantity (integer) - quantity to purchase
   - in_stock (boolean) - whether the product is available

2. Calculate and display:
   - Total cost (price * quantity)
   - Apply a 10% discount if quantity > 5
   - Calculate final price after discount
   - Show all information in a formatted way

3. Demonstrate variable reassignment:
   - Change the quantity to a different value
   - Recalculate the total
   - Print the updated information

4. Use multiple assignment to create three new products in one line:
   - product2, product3, product4 with names of your choice

5. Demonstrate type conversion:
   - Create a string variable with a numeric value (e.g., "150")
   - Convert it to an integer and a float
   - Print both converted values with their types

6. Variable swapping:
   - Create two variables: current_price = 50, new_price = 75
   - Swap their values without using a temporary variable
   - Print before and after values

7. Use augmented assignment operators (+=, -=, *=, etc.):
   - Create a variable points = 100
   - Add 50 points (use +=)
   - Multiply by 2 (use *=)
   - Subtract 30 points (use -=)
   - Print the final points value

BONUS CHALLENGES:
- Create a constant for TAX_RATE (e.g., 0.08 for 8% tax)
- Calculate and display the total with tax
- Use variable unpacking to extract multiple values from a tuple
- Demonstrate the difference between shallow copy and reference for a list

TIPS:
- Use descriptive variable names (snake_case)
- Use f-strings for formatted output
- Add comments explaining each section
- Follow PEP 8 conventions

Your code starts below this line:
"""

# ============================================================
# SECTION 1: Creating Variables for a Product
# ============================================================
# Define product details with appropriate data types
product_name = "Wireless Mouse"  # string: product name
price = 25.99  # float: price per unit
quantity = 8  # integer: number of items to purchase
in_stock = True  # boolean: availability status

print("=" * 60)
print("SECTION 1: Product Variables")
print("=" * 60)
print(f"Product: {product_name}")
print(f"Price per unit: ${price:.2f}")
print(f"Quantity: {quantity}")
print(f"In Stock: {in_stock}")
print()


# ============================================================
# SECTION 2: Calculate Total Cost with Discount
# ============================================================
# Calculate the base total cost
total_cost = price * quantity

# Apply 10% discount if quantity is greater than 5
discount_applied = False
discount_amount = 0

if quantity > 5:
    discount_amount = total_cost * 0.10  # Calculate 10% discount
    total_cost *= 0.9  # Apply discount (multiply by 0.9 = subtract 10%)
    discount_applied = True

print("=" * 60)
print("SECTION 2: Cost Calculation")
print("=" * 60)
print(f"Base Total: ${price * quantity:.2f}")
if discount_applied:
    print(f"Discount (10%): -${discount_amount:.2f}")
print(f"Final Total: ${total_cost:.2f}")
print()


# ============================================================
# SECTION 3: Variable Reassignment and Recalculation
# ============================================================
# Demonstrate how changing a variable affects calculations
print("=" * 60)
print("SECTION 3: Variable Reassignment")
print("=" * 60)
print("Updating quantity from 8 to 3...")
quantity = 3  # Reassign quantity to a new value

# IMPORTANT: Recalculate the total cost with the new quantity
total_cost = price * quantity
discount_applied = False
discount_amount = 0

# Recheck if discount applies with new quantity
if quantity > 5:
    discount_amount = total_cost * 0.10
    total_cost *= 0.9
    discount_applied = True

# FIX: Added ': ' before {in_stock} for proper formatting
print(f"Product: {product_name}, Price: ${price:.2f}, Quantity: {quantity}, In Stock: {in_stock}")
print(f"New Total Cost: ${total_cost:.2f}")
if discount_applied:
    print(f"Discount Applied: Yes (${discount_amount:.2f})")
else:
    print("Discount Applied: No (quantity must be > 5)")
print()


# ============================================================
# SECTION 4: Multiple Assignment
# ============================================================
# Assign values to multiple variables in a single line
product_2, product_3, product_4 = "Keyboard", "Monitor", "Laptop"

print("=" * 60)
print("SECTION 4: Multiple Assignment")
print("=" * 60)
print(f"Product 2: {product_2}")
print(f"Product 3: {product_3}")
print(f"Product 4: {product_4}")
print()


# ============================================================
# SECTION 5: Type Conversion
# ============================================================
# Demonstrate converting between different data types
tmp = "150"  # String representation of a number

# FIX: Added float conversion as required
tmp_int = int(tmp)  # Convert string to integer
tmp_float = float(tmp)  # Convert string to float

print("=" * 60)
print("SECTION 5: Type Conversion")
print("=" * 60)
print(f"Original String: '{tmp}' (type: {type(tmp).__name__})")
print(f"Converted to Integer: {tmp_int} (type: {type(tmp_int).__name__})")
print(f"Converted to Float: {tmp_float} (type: {type(tmp_float).__name__})")
print()


# ============================================================
# SECTION 6: Variable Swapping (Pythonic Way)
# ============================================================
# Swap two variables without using a temporary variable
current_price, new_price = 50, 75

print("=" * 60)
print("SECTION 6: Variable Swapping")
print("=" * 60)
print(f"Before swap: current_price = {current_price}, new_price = {new_price}")

# Python's tuple unpacking allows simultaneous assignment
current_price, new_price = new_price, current_price

print(f"After swap:  current_price = {current_price}, new_price = {new_price}")
print()


# ============================================================
# SECTION 7: Augmented Assignment Operators
# ============================================================
# Demonstrate +=, *=, -= operators for concise code
points = 100

print("=" * 60)
print("SECTION 7: Augmented Assignment Operators")
print("=" * 60)
print(f"Starting points: {points}")

points += 50  # Same as: points = points + 50
print(f"After adding 50 (points += 50): {points}")

points *= 2  # Same as: points = points * 2
print(f"After doubling (points *= 2): {points}")

points -= 30  # Same as: points = points - 30
print(f"After subtracting 30 (points -= 30): {points}")

print(f"Final points: {points}")
print()


# ============================================================
# BONUS SECTION 1: Tax Calculation with Constants
# ============================================================
# Constants are typically named in ALL_CAPS
TAX_RATE = 0.08  # 8% sales tax (constant)

# Calculate tax on the original product
subtotal = price * quantity
tax_amount = subtotal * TAX_RATE
total_with_tax = subtotal + tax_amount

print("=" * 60)
print("BONUS 1: Tax Calculation")
print("=" * 60)
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax Rate: {TAX_RATE * 100:.0f}%")
print(f"Tax Amount: ${tax_amount:.2f}")
print(f"Total with Tax: ${total_with_tax:.2f}")
print()


# ============================================================
# BONUS SECTION 2: Tuple Unpacking
# ============================================================
# Extract multiple values from a tuple in one line
product_info = ("USB Cable", 12.99, 5, True)  # Tuple with product data

# Unpack tuple values into individual variables
name, unit_price, qty, available = product_info

print("=" * 60)
print("BONUS 2: Tuple Unpacking")
print("=" * 60)
print(f"Product Info Tuple: {product_info}")
print(f"Unpacked - Name: {name}, Price: ${unit_price:.2f}, Qty: {qty}, Available: {available}")
print()


# ============================================================
# BONUS SECTION 3: Shallow Copy vs Reference
# ============================================================
# Demonstrate the difference between copying and referencing lists
original_cart = ["Mouse", "Keyboard", "Monitor"]

# Reference: Both variables point to the SAME list object
cart_reference = original_cart  # This is NOT a copy, just another name

# Shallow copy: Creates a NEW list object with the same elements
cart_copy = original_cart.copy()  # or original_cart[:]

print("=" * 60)
print("BONUS 3: Shallow Copy vs Reference")
print("=" * 60)
print(f"Original cart: {original_cart}")
print(f"Reference: {cart_reference}")
print(f"Copy: {cart_copy}")
print()

# Modify the original list
print("Adding 'Headphones' to original cart...")
original_cart.append("Headphones")

print(f"\nAfter modification:")
print(f"Original cart: {original_cart}")
print(f"Reference (CHANGED too!): {cart_reference}")  # Changes because it's the same object
print(f"Copy (UNCHANGED): {cart_copy}")  # Doesn't change because it's a separate object
print()

print("Explanation:")
print("- cart_reference points to the SAME list as original_cart")
print("  (changing one affects both)")
print("- cart_copy is a SEPARATE list with the same initial values")
print("  (changing original_cart doesn't affect cart_copy)")
print()


# ============================================================
# SUMMARY
# ============================================================
print("=" * 60)
print("SUMMARY: Key Concepts Demonstrated")
print("=" * 60)
print("✓ Variable creation with different data types (str, float, int, bool)")
print("✓ Arithmetic calculations and conditional logic")
print("✓ Variable reassignment and recalculation")
print("✓ Multiple assignment in one line")
print("✓ Type conversion (str → int, str → float)")
print("✓ Pythonic variable swapping with tuple unpacking")
print("✓ Augmented assignment operators (+=, *=, -=)")
print("✓ Constants (TAX_RATE) and their usage")
print("✓ Tuple unpacking for multiple values")
print("✓ Difference between shallow copy and reference")
print("=" * 60)
