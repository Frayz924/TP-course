from core.employee import StaffEmployee
from core.employee_list import EmployeeList


def test_sum_avg():
    el = EmployeeList([StaffEmployee(1, "A", 100), StaffEmployee(2, "B", 200)])
    s = el.get_statistics()
    assert s.sum == 300
    assert s.avg == 150
    assert s.median == 150
    assert s.max == 200
    assert s.min == 100


def test_median_even():
    el = EmployeeList([
        StaffEmployee(1, "A", 100),
        StaffEmployee(2, "B", 200),
        StaffEmployee(3, "C", 300),
        StaffEmployee(4, "D", 400),
    ])
    assert el.get_statistics().median == 250


def test_empty():
    s = EmployeeList().get_statistics()
    assert s.sum == 0
    assert s.avg == 0
    assert s.median == 0
    assert s.max == 0
    assert s.min == 0