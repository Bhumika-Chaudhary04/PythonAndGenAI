class MinStack:
    """Stack with O(1) minimum tracking."""

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value):
        self.stack.append(value)

        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)

    def pop(self):
        if not self.stack:
            raise IndexError("Cannot pop from an empty stack")

        value = self.stack.pop()

        if value == self.min_stack[-1]:
            self.min_stack.pop()

        return value

    def get_min(self):
        if not self.min_stack:
            raise IndexError("Cannot get minimum from an empty stack")

        return self.min_stack[-1]


if __name__ == "__main__":
    min_stack = MinStack()
    min_stack.push(3)
    min_stack.push(5)
    min_stack.push(2)

    print(min_stack.get_min())
