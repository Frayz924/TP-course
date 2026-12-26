from presenter.presenter import Presenter
from tests.mocks import MockView
from tests.mock_datasource import MockDataSource
from core.employee import StaffEmployee


def test_presenter():
    view = MockView()
    ds = MockDataSource([StaffEmployee(1, "A", 100), StaffEmployee(2, "B", 200)])
    pres = Presenter(view)
    pres.show_report(ds)
    assert "ShowTotResults(300,150.0,150.0,200,100);" in view.log
    assert "ShowEmployeeList(2 items);" in view.log