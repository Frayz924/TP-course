# SalaryApp — список сотрудников с аналитикой

Курсовая работа по ТП, вариант 2 «Зарплаты сотрудников».

## Предметная область

Список сотрудников с тремя типами оплаты: штатный (оклад), почасовой (ставка × часы),
контрактный (ставка × месяцы). Приложение считает 5 агрегатов: сумма, среднее,
медиана, max, min зарплат.

## Структура проекта

- `core/` — модель: `IEmployee → AEmployee → StaffEmployee / HourlyEmployee / ContractEmployee`,
  `EmployeeList`, `Statistics`, `find_median`, фабрика `create_employee_from_string`
- `data/` — источники данных: `MockDataSource`, `CsvDataSource`, `DbDataSource` (SQLite)
- `presenter/` — MVP: `Presenter`, `IView`, адаптер `Employee4View`
- `views/` — консольный (`ConsoleView`) и GUI (`GuiView`, Tkinter)
- `api/` — REST-сервер на FastAPI + `EmployeeRepository`
- `web/` — веб-клиент (HTML + fetch + CSS)
- `tests/` — pytest: 12 тестов, моки `MockView`, `MockDataSource`
- `data_files/` — CSV с сотрудниками (малый и большой списки)

## Запуск

```powershell
pip install -r requirements.txt

# наполнить SQLite
python fill_db_new.py

# GUI (Tkinter)
python main.py

# консольный вид
python check3_console.py

# тесты
python -m pytest tests -v

# REST API (Swagger: http://127.0.0.1:8000/docs)
uvicorn api.main:app --reload

# веб-клиент (в отдельном окне)
cd web
python -m http.server 5500
# открыть http://127.0.0.1:5500/index.html
