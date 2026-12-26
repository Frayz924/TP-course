class IEmployee:
    """Интерфейс: что должен уметь любой сотрудник."""

    def get_salary(self):
        raise NotImplementedError("Наследник должен реализовать get_salary")

    def get_type(self):
        raise NotImplementedError("Наследник должен реализовать get_type")

    def to_string2(self):
        raise NotImplementedError("Наследник должен реализовать to_string2")


class AEmployee(IEmployee):
    """Базовый класс: общие поля id, name, base_rate."""

    def __init__(self, id_, name, base_rate):
        self.id = id_
        self.name = name
        self.base_rate = base_rate

    def __str__(self):
        return self.get_type() + ": " + self.name + ", salary = " + str(self.get_salary())


class StaffEmployee(AEmployee):
    """Штатный: зарплата = оклад."""

    def get_type(self):
        return "Штатный"

    def get_salary(self):
        return self.base_rate

    def to_string2(self):
        return str(self.base_rate)


class HourlyEmployee(AEmployee):
    """Почасовой: зарплата = ставка * часы."""

    def __init__(self, id_, name, base_rate, hours):
        AEmployee.__init__(self, id_, name, base_rate)
        self.hours = hours

    def get_type(self):
        return "Почасовой"

    def get_salary(self):
        return self.base_rate * self.hours

    def to_string2(self):
        return str(self.base_rate) + " x " + str(self.hours)


class ContractEmployee(AEmployee):
    """Контрактник: зарплата = ставка * месяцы."""

    def __init__(self, id_, name, base_rate, months):
        AEmployee.__init__(self, id_, name, base_rate)
        self.months = months

    def get_type(self):
        return "Контрактный"

    def get_salary(self):
        return self.base_rate * self.months

    def to_string2(self):
        return str(self.base_rate) + " x " + str(self.months)