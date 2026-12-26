from data.datasource import IDataSource


class MockDataSource(IDataSource):
    """Подделка источника данных: список в памяти."""

    def __init__(self, employees):
        self.employees = list(employees)

    def get_employees(self):
        return list(self.employees)

    def employees_count(self):
        return len(self.employees)