from core.employee import StaffEmployee, HourlyEmployee, ContractEmployee


def test_staff_salary():
    e = StaffEmployee(1, "A", 50000)
    assert e.get_salary() == 50000


def test_hourly_salary():
    e = HourlyEmployee(1, "B", 500, 160)
    assert e.get_salary() == 80000


def test_contract_salary():
    e = ContractEmployee(1, "C", 30000, 12)
    assert e.get_salary() == 360000


def test_types():
    assert StaffEmployee(1, "A", 1).get_type() == "Штатный"
    assert HourlyEmployee(1, "B", 1, 1).get_type() == "Почасовой"
    assert ContractEmployee(1, "C", 1, 1).get_type() == "Контрактный"