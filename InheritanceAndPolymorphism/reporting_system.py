class Report:
    """Base report class."""

    def generate(self):
        print("Generating report...")


class PDFReport(Report):
    """PDF report implementation."""

    def generate(self):
        print("Generating PDF report...")


class ExcelReport(Report):
    """Excel report implementation."""

    def generate(self):
        print("Generating Excel report...")


if __name__ == "__main__":
    reports = [PDFReport(), ExcelReport()]

    for report in reports:
        report.generate()
