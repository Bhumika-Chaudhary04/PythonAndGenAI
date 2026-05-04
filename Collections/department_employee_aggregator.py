from collections import defaultdict


def group_employees_by_department(employee_records):
    departments = defaultdict(list)

    for department, employee in employee_records:
        departments[department].append(employee)

    return dict(departments)


if __name__ == "__main__":
    records = [("IT", "Alex"), ("HR", "Riya"), ("IT", "John")]
    print(group_employees_by_department(records))
