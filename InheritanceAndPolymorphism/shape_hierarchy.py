class Shape:
    """Base shape class."""

    def area(self):
        raise NotImplementedError("Subclasses must implement area.")

    def perimeter(self):
        raise NotImplementedError("Subclasses must implement perimeter.")


class Rectangle(Shape):
    """Rectangle shape."""

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


class Circle(Shape):
    """Circle shape."""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(3.14 * self.radius * self.radius, 2)

    def perimeter(self):
        return round(2 * 3.14 * self.radius, 2)


if __name__ == "__main__":
    shapes = [Rectangle(10, 5), Circle(7)]

    for shape in shapes:
        print(shape.area())
