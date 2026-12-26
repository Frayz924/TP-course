from core.employee_list import EmployeeList
from presenter.adapter import adapt
from data.csv_datasource import CsvDataSource
from data.db_datasource import DbDataSource
from data.mock_datasource import MockDataSource


class Presenter:
    """Управляет формой через интерфейс IView. Логика — здесь, не в форме."""

    def __init__(self, view):
        self.view = view

    def show_report(self, datasource):
        employees = datasource.get_employees()
        employee_list = EmployeeList(employees)
        stats = employee_list.get_statistics()
        self.view.show_tot_results(stats)

        view_list = []
        for e in employees:
            view_list.append(adapt(e))
        self.view.show_employee_list(view_list)

    def show_big_list(self, datasource):
        employees = datasource.get_employees()
        employee_list = EmployeeList()
        employee_list.subscribe_percent(self.view.one_more_percent)

        i = 0
        for e in employees:
            employee_list.add(e)
            i = i + 1
            if i % 50 == 0:
                employee_list.notify_percent()

        stats = employee_list.get_statistics()
        self.view.show_tot_results(stats)

        view_list = []
        for e in employees:
            view_list.append(adapt(e))
        self.view.show_employee_list(view_list)

    def get_datasource(self, source_type):
        if source_type == "file":
            return CsvDataSource("data_files/employees.csv")
        if source_type == "db":
            return DbDataSource("employees.db")
        return MockDataSource([])
    
    def delete_employee(self, source_type, id_):
        """Удалить сотрудника по id из выбранного источника."""
        if source_type == "db":
            ds = self.get_datasource("db")
            ds.delete_employee(id_)
        else:
            # CSV: перезаписываем файл без строки с этим id
            from data.csv_datasource import CsvDataSource
            ds = CsvDataSource("data_files/employees.csv")
            employees = ds.get_employees()
            lines = ["type;name;rate;extra"]
            for e in employees:
                if e.id == id_:
                    continue
                type_code = 0
                if e.get_type() == "Почасовой":
                    type_code = 1
                elif e.get_type() == "Контрактный":
                    type_code = 2
                extra = 0
                if hasattr(e, "hours"):
                    extra = e.hours
                if hasattr(e, "months"):
                    extra = e.months
                lines.append(str(type_code) + ";" + e.name + ";" + str(e.base_rate) + ";" + str(extra))
            f = open("data_files/employees.csv", "w", encoding="utf-8")
            for line in lines:
                f.write(line + "\n")
            f.close()
        self.show_report(self.get_datasource(source_type))

    def get_big_datasource(self):
        return CsvDataSource("data_files/employees_big.csv")
    def add_employee(self, source_type, type_code, name, rate, extra):
        """Добавить сотрудника в выбранный источник (CSV или БД)."""
        src = str(type_code) + ";" + name + ";" + str(rate) + ";" + str(extra)
        if source_type == "db":
            ds = self.get_datasource("db")
            ds.add_employee(src)
        else:
            # CSV: дописываем строку в файл
            f = open("data_files/employees.csv", "a", encoding="utf-8")
            f.write("\n" + src)
            f.close()
        self.show_report(self.get_datasource(source_type))