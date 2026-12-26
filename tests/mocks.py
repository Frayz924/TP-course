from presenter.view import IView


class MockView(IView):
    """Вид-пустышка: ничего не показывает, только пишет в лог."""

    def __init__(self):
        self.log = ""
        self.yes = True

    def ask_yes_or_no(self, question):
        self.log = self.log + "AskYesNo(" + question + ");"
        return self.yes

    def show_message(self, msg):
        self.log = self.log + "ShowMessage(" + msg + ");"

    def show_employee_list(self, employees):
        self.log = self.log + "ShowEmployeeList(" + str(len(employees)) + " items);"

    def show_tot_results(self, stats):
        self.log = self.log + "ShowTotResults(" + str(stats.sum) + "," + \
                   str(stats.avg) + "," + str(stats.median) + "," + \
                   str(stats.max) + "," + str(stats.min) + ");"

    def one_more_percent(self):
        self.log = self.log + "Percent;"