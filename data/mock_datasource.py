from data.datasource import IDataSource


class MockDataSource(IDataSource):
    """Просто список в памяти. Нужен для тестов."""

    def __init__(self, employees):
        self.employees = list(employees)

    def get_employees(self):
        return list(self.employees)