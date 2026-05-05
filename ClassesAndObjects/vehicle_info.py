class Vehicle:
    """Store and display vehicle details."""

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print(f"Brand: {self.brand}, Model: {self.model}")


if __name__ == "__main__":
    vehicle = Vehicle("Tesla", "Model 3")

    vehicle.display()
