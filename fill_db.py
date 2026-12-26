from data.db_datasource import DbDataSource
db = DbDataSource("employees.db")
db.add_employee("0;Иванов;50000;0")
db.add_employee("1;Петров;500;160")
db.add_employee("2;Сидоров;30000;12")
db.add_employee("0;Кузнецова;65000;0")
db.add_employee("1;Смирнов;450;180")
db.add_employee("2;Орлов;25000;6")
print("DB count =", db.employees_count())
