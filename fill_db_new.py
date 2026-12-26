from data.db_datasource import DbDataSource

db = DbDataSource("employees.db")
db.add_employee("0;БД_Сидоренко;82000;0")
db.add_employee("1;БД_Козлов;680;190")
db.add_employee("2;БД_Новиков;42000;17")
db.add_employee("0;БД_Лебедева;74000;0")
db.add_employee("1;БД_Тихонов;550;145")
db.add_employee("2;БД_Громова;36000;9")
print("DB count =", db.employees_count())