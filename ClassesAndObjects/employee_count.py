class Employee:
    """Track how many employee objects have been created."""

    count = 0

    def __init__(self, name):
        self.name = name
        Employee.count += 1


if __name__ == "__main__":
    employee_1 = Employee("Alex")
    employee_2 = Employee("Riya")

    print(Employee.count)
