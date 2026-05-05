class Employee:
    """Base employee class."""

    def __init__(self, name, department):
        self.name = name
        self.department = department


class Manager(Employee):
    """Manager adds team size to employee details."""

    def __init__(self, name, department, team_size):
        super().__init__(name, department)
        self.team_size = team_size

    def display(self):
        print(
            f"Manager: {self.name} | "
            f"Department: {self.department} | "
            f"Team Size: {self.team_size}"
        )


if __name__ == "__main__":
    manager = Manager("Alex", "IT", 10)

    manager.display()
