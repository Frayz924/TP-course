import csv
from data.datasource import IDataSource
from core.factory import create_employee_from_string


class CsvDataSource(IDataSource):
    """Читает сотрудников из CSV-файла."""

    def __init__(self, path):
        self.path = path

    def get_employees(self):
        result = []
        f = open(self.path, "r", encoding="utf-8")
        reader = csv.DictReader(f, delimiter=";")
        i = 0
        for row in reader:
            i = i + 1
            src = row["type"] + ";" + row["name"] + ";" + row["rate"] + ";" + row["extra"]
            e = create_employee_from_string(src)
            if e is not None:
                e.id = i
                result.append(e)
        f.close()
        return result