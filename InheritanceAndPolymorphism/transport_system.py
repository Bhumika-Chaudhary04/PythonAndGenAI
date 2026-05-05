class Vehicle:
    """Base vehicle class."""

    def __init__(self, brand):
        self.brand = brand


class Car(Vehicle):
    """Car adds model information."""

    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model


class ElectricCar(Car):
    """ElectricCar adds battery percentage."""

    def __init__(self, brand, model, battery):
        super().__init__(brand, model)
        self.battery = battery

    def display(self):
        print(f"Brand: {self.brand} | Model: {self.model} | Battery: {self.battery}%")


if __name__ == "__main__":
    electric_car = ElectricCar("Tesla", "Model X", 90)

    electric_car.display()
