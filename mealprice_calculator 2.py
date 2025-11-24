# Ask for prices of child and adult meal.
Child_meal_price =float(input("What is the price of the child's meal? "))
Adult_meal_price =float(input("What is the price of the adult meal? "))

# Ask for number of children and adults.
num_children = int(input("How many children are there? "))
num_adults = int(input("How many adults are there? "))

# Compute subtotal
subtotal = (Child_meal_price * num_children) + (Adult_meal_price * num_adults) 
print (f"\nsubtotal: ${subtotal:.2f}")

#Ask for the sales of tax rate 
Sales_tax_rate = float(input("What is the sales of tax rate? "))

# Compute sales tax
sales_tax = subtotal * (Sales_tax_rate / 100)
print ("Sales Tax: ${sales_tax:.2f}")

# Compute total
total = subtotal + sales_tax
print(f"Total: ${total:.2f}")

# Ask for payment amount
payment_amount = float(input("What is the payment_amount? "))

# Compute change
change = payment_amount = total
print (f"change: ${change: 2f}")





