from presenter.view import IView


class ConsoleView(IView):
    def ask_yes_or_no(self, question):
        answer = input(question + " (y/n): ")
        return answer.lower() == "y"

    def show_message(self, msg):
        print(msg)

    def show_employee_list(self, employees):
        print("ID  Name            Type       Rate      Extra   Salary")
        for e in employees:
            print(str(e.id).ljust(4) + e.name.ljust(16) + e.type.ljust(11) +
                  e.rate.ljust(10) + e.extra.ljust(8) + e.salary)

    def show_tot_results(self, stats):
        print("Sum = " + str(round(stats.sum, 2)))
        print("Avg = " + str(round(stats.avg, 2)))
        print("Median = " + str(round(stats.median, 2)))
        print("Max = " + str(round(stats.max, 2)))
        print("Min = " + str(round(stats.min, 2)))

    def one_more_percent(self):
        print(".", end="")