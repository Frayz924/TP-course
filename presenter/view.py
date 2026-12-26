class IView:
    """Что должна уметь форма (любая — консольная или GUI)."""

    def ask_yes_or_no(self, question):
        raise NotImplementedError

    def show_message(self, msg):
        raise NotImplementedError

    def show_employee_list(self, employees):
        raise NotImplementedError

    def show_tot_results(self, stats):
        raise NotImplementedError

    def one_more_percent(self):
        raise NotImplementedError