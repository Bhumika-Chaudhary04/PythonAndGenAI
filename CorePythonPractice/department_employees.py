# Problem 9: Print employees from a department entered by the user.

departments = {
    "HR": {
        1: "Anjali",
        2: "Karan",
    },
    "IT": {
        3: "Priya",
        4: "Rahul",
    },
    "Sales": {
        5: "Sneha",
        6: "Vikram",
    },
}

department_name = input("Enter department name: ")

if department_name in departments:
    print("Employees in", department_name, "department:")

    for employee_id, employee_name in departments[department_name].items():
        print(employee_id, "-", employee_name)
else:
    print("Department not found.")
