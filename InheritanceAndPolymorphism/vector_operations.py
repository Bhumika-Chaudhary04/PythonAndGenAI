class Vector:
    """Vector with overloaded addition and equality operators."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y


if __name__ == "__main__":
    v1 = Vector(1, 2)
    v2 = Vector(3, 4)
    v3 = v1 + v2

    print(v3.x, v3.y, v1 == v2)
