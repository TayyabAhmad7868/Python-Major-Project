#  

# ==========================================
# RETAIL DISCOUNT ENGINE
# ==========================================

# FUNCTION 1: Calculate Final Price

def final_price(price, discount_pct=0, loyalty=False, tax_pct=12):
    """
    Calculate final price after discount and tax.
    Loyalty members get an extra 5% discount.
    """

    # Validate price
    if price < 0:
        raise ValueError("Price cannot be negative.")

    # Validate discount
    if not 0 <= discount_pct <= 100:
        raise ValueError("Invalid discount percentage.")

    # Validate tax
    if not 0 <= tax_pct <= 100:
        raise ValueError("Invalid tax percentage.")

    # Calculate main discount
    discount = price * discount_pct / 100
    amount = price - discount

    # Apply extra loyalty discount
    if loyalty:
        amount = amount - (amount * 5 / 100)

    # Calculate tax
    tax = amount * tax_pct / 100

    # Calculate final amount
    total = amount + tax

    return round(total, 2)


# FUNCTION 2: Calculate Savings

def savings(price, final):
    """
    Calculate the amount saved by customer.
    Final represents the price before tax.
    """

    return round(price - final, 2)

# ==========================================
# MAIN PROGRAM
# ==========================================

price = 2000

print("================================")
print("     RETAIL DISCOUNT ENGINE")
print("================================")

# Get loyalty membership
loyalty_input = input("Are you a loyalty member? (yes/no): ")

if loyalty_input.strip().lower() == "yes":
    loyalty = True
else:
    loyalty = False

# ==========================================
# THREE DIFFERENT PROMOTIONS
# ==========================================

p1 = final_price(2000, 10, False, 12)

p2 = final_price(price=2000, discount_pct=15, loyalty=True,tax_pct= 12)

p3 = final_price(2000)

print("\n--- THREE PROMOTIONS ---")

print("Promotion 1 (10% Discount):", p1)
print("Promotion 2 (15% + Loyalty):", p2)
print("Promotion 3 (Default Values):", p3)


# ==========================================
# CUSTOMER FINAL BILL
# ==========================================

result = final_price(price, 10, loyalty)

# Calculate savings before tax
discounted_amount = final_price(price, 10, loyalty, 0)

print("\n--- CUSTOMER BILL ---")

print("Original Price:", price)
print("Final Price:", result)
print("Customer Savings:", savings(price, discounted_amount))

# ==========================================
# TESTING SECTION
# ==========================================

print("\n================================")
print("          PROJECT TESTING")
print("================================")

# 1. TYPICAL TESTING

print("\n--- TYPICAL TESTING ---")

print("Normal Purchase:", final_price(2000, 10))
print("Loyalty Purchase:", final_price(2000, 10, True))
print("Different Tax:", final_price(2000, 10, False, 18))

# 2. BOUNDARY TESTING

print("\n--- BOUNDARY TESTING ---")

# Zero discount
print("Zero Discount:", final_price(2000, 0))

# Maximum discount
print("100% Discount:", final_price(2000, 100))

# Zero tax
print("Zero Tax:", final_price(2000, 10, False, 0))

# Zero product price
print("Zero Price:", final_price(0, 10))


# 3. INVALID TESTING

print("\n--- INVALID TESTING ---")

# Negative price
try:
    final_price(-2000, 10)
except ValueError:
    print("Negative Price: Invalid Input")

# Invalid discount
try:
    final_price(2000, 150)
except ValueError:
    print("Invalid Discount: Invalid Input")

# Negative tax
try:
    final_price(2000, 10, False, -5)
except ValueError:
    print("Negative Tax: Invalid Input")

print("\n===== PROJECT COMPLETED =====")
