def clean_customer_data(customers):
    return [customer for customer in customers if customer]


if __name__ == "__main__":
    customers = ["Alex", "", "John", None, "Riya"]
    print(clean_customer_data(customers))
