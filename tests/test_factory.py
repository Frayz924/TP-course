from core.factory import create_employee_from_string
from core.employee import StaffEmployee, HourlyEmployee, ContractEmployee


def test_factory_staff():
    e = create_employee_from_string("0;Иванов;50000;0")
    assert isinstance(e, StaffEmployee)
    assert e.name == "Иванов"


def test_factory_hourly():
    e = create_employee_from_string("1;Петров;500;160")
    assert isinstance(e, HourlyEmployee)
    assert e.get_salary() == 80000


def test_factory_contract():
    e = create_employee_from_string("2;Сидоров;30000;12")
    assert isinstance(e, ContractEmployee)
    assert e.get_salary() == 360000


def test_factory_unknown():
    e = create_employee_from_string("9;Кто-то;1;1")
    assert e is None