def create_product_price_dictionary(products, prices):
    return dict(zip(products, prices))


if __name__ == "__main__":
    products = ["Laptop", "Phone", "Tablet"]
    prices = [70000, 30000, 25000]
    print(create_product_price_dictionary(products, prices))
