class Temperature:
    """Convert temperatures between Celsius and Fahrenheit."""

    def to_celsius(self, fahrenheit):
        return (fahrenheit - 32) * 5 / 9

    def to_fahrenheit(self, celsius):
        return (celsius * 9 / 5) + 32


if __name__ == "__main__":
    temperature = Temperature()

    print(temperature.to_fahrenheit(0))
