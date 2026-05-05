class Company:
    """Parent class with a shared class variable."""

    name = "TechCorp"


class HR(Company):
    pass


class IT(Company):
    pass


if __name__ == "__main__":
    print(HR.name, IT.name)
