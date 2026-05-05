class Student:
    """Record student attendance."""

    def __init__(self, name):
        self.name = name
        self.attendance = "Not Marked"

    def mark_present(self):
        self.attendance = "Present"

    def mark_absent(self):
        self.attendance = "Absent"


if __name__ == "__main__":
    student = Student("Alex")
    student.mark_present()

    print(student.attendance)
