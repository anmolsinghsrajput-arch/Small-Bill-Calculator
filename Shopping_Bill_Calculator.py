# Write a program that acts like a small shopping bill system using int, float, str, lists, loops, and type conversion.
# First, ask the user:
# text
# How many items do you want to buy?
# Store this as an int.
# Then, for each item (use a for loop):
# Ask for item name (string), e.g. "Apple".
# Ask for price per unit (float), e.g. 15.5.
# Ask for quantity (int), e.g. 3.
# Store:
# all names in a list of str: item_names
# all total prices (price * quantity) in a list of float: item_totals.
# After the loop, your program should:
# Print each item and its total like:
# text
# Apple : 46.5
# Milk : 50.0
# Compute the grand total (sum of all item_totals) and print it
# Ask for a discount percentage as float (for example 10 for 10%).
# Calculate and print:
# amount of discount,
# final amount after discount.
# Extra requirement:
# If the user enters quantity as a string that is not a number (like "two"), your code should not crash; you can assume for now that user will enter valid numbers, so you don’t need try/except.
# Shopping Bill Calculator


num_items = int(input("How many items do you want to buy? "))

item_names = []   
item_totals = []  

for i in range(num_items):
    print("\nItem", i + 1)

    name = input("Enter item name: ")         
    price = float(input("Enter price per unit: ")) 
    qty = int(input("Enter quantity: "))        

    total_for_item = price * qty              

    item_names.append(name)
    item_totals.append(total_for_item)

print("\n--- Bill Details ---")
for i in range(num_items):
    print(item_names[i], ":", item_totals[i])


grand_total = 0.0
for t in item_totals:
    grand_total += t

print("Grand total:", grand_total)


discount_percent = float(input("Enter discount percentage (e.g. 10 for 10%): "))

discount_amount = (discount_percent / 100) * grand_total
final_amount = grand_total - discount_amount

print("Discount amount:", discount_amount)
print("Final amount to pay:", final_amount)

