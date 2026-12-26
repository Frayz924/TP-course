import sqlite3
from data.datasource import IDataSource
from core.factory import create_employee_from_string


class DbDataSource(IDataSource):
    """Читает/пишет сотрудников в SQLite-файл."""

    def __init__(self, db_path="employees.db"):
        self.db_path = db_path
        self._create_table_if_not_exists()

    def _create_table_if_not_exists(self):
        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "CREATE TABLE IF NOT EXISTS employees "
            "(id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "type INTEGER, name TEXT, rate REAL, extra REAL)"
        )
        conn.commit()
        conn.close()

    def get_employees(self):
        result = []
        conn = sqlite3.connect(self.db_path)
        cursor = conn.execute("SELECT id, type, name, rate, extra FROM employees")
        for row in cursor:
            src = str(row[1]) + ";" + row[2] + ";" + str(row[3]) + ";" + str(row[4])
            e = create_employee_from_string(src)
            if e is not None:
                e.id = row[0]
                result.append(e)
        conn.close()
        return result

    def employees_count(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.execute("SELECT COUNT(*) FROM employees")
        count = cursor.fetchone()[0]
        conn.close()
        return count
    
    def delete_employee(self, id_):
        conn = sqlite3.connect(self.db_path)
        conn.execute("DELETE FROM employees WHERE id = ?", (id_,))
        conn.commit()
        conn.close()

    def add_employee(self, src):
        parts = src.split(";")
        type_code = int(parts[0])
        name = parts[1]
        rate = float(parts[2])
        extra = 0
        if len(parts) > 3:
            extra = float(parts[3])

        conn = sqlite3.connect(self.db_path)
        conn.execute(
            "INSERT INTO employees (type, name, rate, extra) VALUES (?, ?, ?, ?)",
            (type_code, name, rate, extra)
        )
        conn.commit()
        conn.close()