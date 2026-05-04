principal = 1000
rate = 5
years = 3
current_year = 1

while current_year <= years:
    principal *= 1 + rate / 100
    print(f"Year {current_year}: {round(principal, 2)}")
    current_year += 1
