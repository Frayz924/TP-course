class IDataSource:
    """Что должен уметь любой источник данных."""

    def get_employees(self):
        raise NotImplementedError("Наследник должен реализовать get_employees")

    def employees_count(self):
        return len(self.get_employees())