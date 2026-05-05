class Exporter:
    """Base exporter class."""

    def export(self, data):
        print("Exporting data...")


class CSVExporter(Exporter):
    """CSV export implementation."""

    def export(self, data):
        print("Exporting data as CSV...")


class JSONExporter(Exporter):
    """JSON export implementation."""

    def export(self, data):
        print("Exporting data as JSON...")


class XMLExporter(Exporter):
    """XML export implementation."""

    def export(self, data):
        print("Exporting data as XML...")


if __name__ == "__main__":
    data = {"name": "Alex"}

    for exporter in [CSVExporter(), JSONExporter(), XMLExporter()]:
        exporter.export(data)
