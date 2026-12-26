from core.employee import StaffEmployee, HourlyEmployee, ContractEmployee


def create_employee_from_string(src):
    """Строка '0;Иванов;50000;0' -> объект сотрудника."""
    parts = src.strip().split(";")
    type_code = parts[0]
    name = parts[1]
    rate = float(parts[2])
    extra = 0
    if len(parts) > 3:
        extra = float(parts[3])

    if type_code == "0":
        return StaffEmployee(0, name, rate)
    if type_code == "1":
        return HourlyEmployee(0, name, rate, extra)
    if type_code == "2":
        return ContractEmployee(0, name, rate, extra)
    return None