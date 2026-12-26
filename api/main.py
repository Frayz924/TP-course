from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from core.employee_list import EmployeeList
from api.repository import EmployeeRepository

app = FastAPI(title="Salary API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"])

repo = EmployeeRepository("employees.db")

TYPE_NAMES = {0: "Штатный", 1: "Почасовой", 2: "Контрактный"}


def employee_to_dict(e):
    return {
        "id": e.id,
        "type": e.get_type(),
        "name": e.name,
        "salary": e.get_salary(),
    }


@app.get("/api/employees")
def get_employees(type: int = None):
    employees = repo.get_all()
    if type is not None:
        filtered = []
        for e in employees:
            if TYPE_NAMES.get(type) == e.get_type():
                filtered.append(e)
        employees = filtered
    result = []
    for e in employees:
        result.append(employee_to_dict(e))
    return result


@app.get("/api/employees/{id_}")
def get_employee(id_: int):
    e = repo.get_by_id(id_)
    if e is None:
        raise HTTPException(status_code=404, detail="not found")
    return employee_to_dict(e)


@app.post("/api/employees")
def add_employee(body: dict):
    type_code = body["type"]
    name = body["name"]
    rate = body["rate"]
    extra = body.get("extra", 0)
    if type_code not in (0, 1, 2):
        raise HTTPException(status_code=400, detail="bad type")
    repo.add(type_code, name, rate, extra)
    return {"status": "ok"}


@app.get("/api/statistics")
def get_statistics(type: int = None):
    employees = repo.get_all()
    if type is not None:
        filtered = []
        for e in employees:
            if TYPE_NAMES.get(type) == e.get_type():
                filtered.append(e)
        employees = filtered
    stats = EmployeeList(employees).get_statistics()
    return {
        "sum": stats.sum,
        "avg": stats.avg,
        "median": stats.median,
        "max": stats.max,
        "min": stats.min,
    }
@app.get("/")
def root():
    return {"message": "Salary API. Откройте /docs или /api/employees"}