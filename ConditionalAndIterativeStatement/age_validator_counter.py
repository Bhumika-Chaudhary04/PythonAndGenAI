customer_ages = [16, 21, 18, 25, 14]
eligible_customer_count = 0

for age in customer_ages:
    if age > 18:
        eligible_customer_count += 1

print(f"Number of customers above 18: {eligible_customer_count}")
