class Employee:
    """Base class for employees."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    """Manager inherits Employee and adds bonus."""

    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def total_salary(self):
        return self.salary + self.bonus


if __name__ == "__main__":
    manager = Manager("Riya", 60000, 10000)

    print(manager.total_salary())
