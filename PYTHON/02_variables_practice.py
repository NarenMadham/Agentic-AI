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

# Write your solution here:
product_name = "p1"
price = 10
quantity = 20
in_stock = True

total_cost = price * quantity
if quantity > 5:
    total_cost *= 0.9
    
print(f"Product: {product_name}, Price: {price}, Quantity: {quantity}, InStock{in_stock}")

quantity = 13
total_cost = price * quantity

print(f"Product: {product_name}, Price: {price}, Quantity: {quantity}, InStock{in_stock}")


product_2, product_3, product_4 = "p2", "p3", "p4"
tmp = "150"
tmp_int = int(tmp)

print(f"string: {tmp} and Int: {tmp_int}")

current_price, new_price = 50, 75
print(f"Before : {current_price} and {new_price}")
current_price, new_price = new_price, current_price
print(f"After : {current_price} and {new_price}")

points = 100
points += 50
points *= 2
points -= 30

print(f"Points: {points}")
