# Problem 4: Calculate the final price after discount.

product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
discount_rate = float(input("Enter discount rate percentage: "))

discount_amount = price * discount_rate / 100
final_price = price - discount_amount

print("Product:", product_name)
print("Final price:", round(final_price, 2))
