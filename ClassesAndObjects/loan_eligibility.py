class LoanApplicant:
    """Check loan eligibility using salary and credit score."""

    def __init__(self, name, salary, credit_score):
        self.name = name
        self.salary = salary
        self.credit_score = credit_score

    def is_eligible(self):
        return self.salary > 50000 and self.credit_score > 700


if __name__ == "__main__":
    applicant = LoanApplicant("Riya", 80000, 750)

    print(applicant.is_eligible())
