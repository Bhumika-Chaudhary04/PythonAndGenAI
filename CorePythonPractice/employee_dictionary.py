# Problem 5: Store employee data in a dictionary and retrieve it by ID.

employees = {
    101: {"name": "Amit", "salary": 50000},
    102: {"name": "Neha", "salary": 60000},
    103: {"name": "Ravi", "salary": 55000},
}

employee_id = int(input("Enter employee ID to search: "))

if employee_id in employees:
    print("Employee ID:", employee_id)
    print("Name:", employees[employee_id]["name"])
    print("Salary:", employees[employee_id]["salary"])
else:
    print("Employee not found.")
