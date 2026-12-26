from data.db_datasource import DbDataSource


class EmployeeRepository:
    """Прослойка между API и базой. Прячет SQL."""

    def __init__(self, db_path="employees.db"):
        self.ds = DbDataSource(db_path)

    def get_all(self):
        return self.ds.get_employees()

    def get_by_id(self, id_):
        employees = self.get_all()
        for e in employees:
            if e.id == int(id_):
                return e
        return None

    def add(self, type_code, name, rate, extra):
        src = str(type_code) + ";" + name + ";" + str(rate) + ";" + str(extra)
        self.ds.add_employee(src)