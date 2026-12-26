class Statistics:
    """Просто контейнер для 5 чисел."""

    def __init__(self, sum_, avg, median, max_, min_):
        self.sum = sum_
        self.avg = avg
        self.median = median
        self.max = max_
        self.min = min_


def find_median(numbers):
    """Медиана: сортируем, берём середину. Если чётно — среднее двух."""
    if len(numbers) == 0:
        return 0
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    middle = n // 2
    if n % 2 == 1:
        return sorted_nums[middle]
    return (sorted_nums[middle - 1] + sorted_nums[middle]) / 2


class EmployeeList:
    """Список сотрудников + статистика + наблюдатель."""

    def __init__(self, employees=None):
        if employees is None:
            self.employees = []
        else:
            self.employees = list(employees)
        self.percent_listeners = []

    def add(self, employee):
        self.employees.append(employee)

    def clear(self):
        self.employees = []

    def get_list(self):
        return list(self.employees)

    def subscribe_percent(self, callback):
        self.percent_listeners.append(callback)

    def notify_percent(self):
        for callback in self.percent_listeners:
            callback()

    def get_statistics(self):
        salaries = []
        for e in self.employees:
            salaries.append(e.get_salary())

        if len(salaries) == 0:
            return Statistics(0, 0, 0, 0, 0)

        total = 0
        for s in salaries:
            total = total + s

        avg = total / len(salaries)
        med = find_median(salaries)
        mx = salaries[0]
        mn = salaries[0]
        for s in salaries:
            if s > mx:
                mx = s
            if s < mn:
                mn = s

        return Statistics(total, avg, med, mx, mn)