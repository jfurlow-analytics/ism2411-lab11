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
