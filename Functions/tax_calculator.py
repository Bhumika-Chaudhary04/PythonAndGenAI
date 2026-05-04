def calculate_net_salary(gross, tax_rate):
    tax_amount = gross * tax_rate / 100
    return gross - tax_amount

print(calculate_net_salary(50000, 10))
