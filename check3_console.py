from views.console_view import ConsoleView
from presenter.presenter import Presenter
from data.csv_datasource import CsvDataSource

view = ConsoleView()
pres = Presenter(view)
ds = CsvDataSource("data_files/employees.csv")
pres.show_report(ds)