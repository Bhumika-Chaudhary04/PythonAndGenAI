class Product:
    """Manage product stock in an online store."""

    def __init__(self, name, stock, price=0):
        self.name = name
        self.stock = stock
        self.price = price

    def add_stock(self, quantity):
        self.stock += quantity

    def sell(self, quantity):
        if quantity <= self.stock:
            self.stock -= quantity
        else:
            print("Not enough stock available.")


if __name__ == "__main__":
    product = Product("Laptop", 5)
    product.sell(2)

    print(product.stock)
