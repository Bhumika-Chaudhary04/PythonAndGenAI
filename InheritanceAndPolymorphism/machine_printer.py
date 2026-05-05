class Machine:
    """Base machine class."""

    def start(self):
        print("Machine started...")


class Printer(Machine):
    """Printer overrides the start method."""

    def start(self):
        print("Printer started printing...")


if __name__ == "__main__":
    printer = Printer()

    printer.start()
