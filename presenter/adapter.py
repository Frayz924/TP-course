class Employee4View:
    """То, что нужно показать в таблице формы: 6 полей."""

    def __init__(self, id_, name, type_, rate, extra, salary):
        self.id = id_
        self.name = name
        self.type = type_
        self.rate = rate
        self.extra = extra
        self.salary = salary


def adapt(employee):
    rate = ""
    extra = "—"
    if hasattr(employee, "base_rate"):
        rate = str(employee.base_rate)
    if hasattr(employee, "hours"):
        extra = str(employee.hours)
    if hasattr(employee, "months"):
        extra = str(employee.months)
    return Employee4View(
        employee.id,
        employee.name,
        employee.get_type(),
        rate,
        extra,
        str(round(employee.get_salary(), 2))
    )