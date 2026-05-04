def serialize_employee_data(employee_records):
    return [
        {"name": name, "department": department}
        for name, department in employee_records
    ]


if __name__ == "__main__":
    employees = [("Alex", "IT"), ("Riya", "HR")]
    print(serialize_employee_data(employees))
