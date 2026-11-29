# Reflection
# 1. I would use .get() for optional fields, such as a customer's email, so a
#    missing value can fall back to a message. I would use brackets for fields
#    my code requires, such as the customer's tier when calculating a discount,
#    so a missing field raises an error I can investigate.
#
# 2. Grouping transactions by region and adding their amounts reminds me of an
#    Excel PivotTable that sums sales by region. A Python script can run the same
#    calculation on new exports or many files without rebuilding the summary
#    each time.

# Exercise 1: One customer
customer = {
    "name": "Alice",
    "email": "alice@example.com",
    "tier": "gold",
    "ytd_spend": 1250.00,
}
print(customer["name"])
print(customer["email"])
print(customer["tier"])
print(customer["ytd_spend"])
print(customer)

# Exercise 2: Update and add
customer["phone"] = "202-555-0142"
print(customer)
customer["tier"] = "platinum"
print(customer)
del customer["email"]
print(customer)

# Exercise 3: Safe lookup
print(customer.get("email", "no email on file"))
try:
    print(customer["email"])
except KeyError as error:
    print(f"KeyError caught for missing key {error}")

# Exercise 4: Iterate
for key, value in customer.items():
    print(f"{key}: {value}")

# .items() yields key-value pairs. Iterating over the dictionary directly
# yields keys, and customer[key] can retrieve each value if needed.
for key in customer:
    print(key)

# Exercise 5: Lookup table
tier_discounts = {"bronze": 0, "silver": 0.05, "gold": 0.10, "platinum": 0.15}
tier = customer["tier"]
discount_rate = tier_discounts.get(tier, 0)
purchase = 200
final_price = purchase * (1 - discount_rate)
print(f"Tier: {tier} | Discount: {discount_rate:.0%} | Final price: ${final_price:.2f}")

# Exercise 6: List of dicts
customers = [
    customer,
    {
        "name": "Ben",
        "email": "ben@example.com",
        "tier": "silver",
        "ytd_spend": 540.00,
    },
    {
        "name": "Camila",
        "email": "camila@example.com",
        "tier": "gold",
        "ytd_spend": 930.00,
    },
]
purchase = 300
for record in customers:
    tier = record["tier"]
    discount_amount = purchase * tier_discounts.get(tier, 0)
    print(f"{record['name']} | {tier} | Discount: ${discount_amount:.2f}")
