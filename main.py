from fastapi import FastAPI, HTTPException
# from employees import employees
# from models import EmployeeModel, EmployeeResponse
from app.routes import app_router
import app.models # This should be there
# from app.db.database import engine
# from app.db.session import Base

# all models should register in the db but now we are doing this with alembic
# Base.metadata.create_all(engine) # alembic takes care

app  = FastAPI(
  title="Ganesh API"
)

app.include_router(app_router)

# @app.get("/employees", response_model=list[EmployeeResponse])
# async def get_employees():
#   return employees

# @app.post("/employees")
# def create_employees(employee: EmployeeModel):
#   # new_employee = {
#   #   "id" : len(employees) + 1,
#   #   "name" : employee.name,
#   #   "email" : employee.email,
#   #   "department" : employee.department,
#   #   "salary" : employee.salary
#   # }
#   new_employee = {
#     "id" : len(employees) + 1,
#     **employee.model_dump()
#   }
#   employees.append(new_employee)

#   return {
#     "message" : "Employee created!",
#     "employees" : new_employee
#   }

# @app.put("/employees/{employee_id}")
# def update_employee(employee_id: int, employee: EmployeeModel):
#   for emp in employees:
#     print("Inside for loop")
#     print(emp["id"])
#     if emp["id"] == employee_id:
#       emp["name"] = employee.name
#       emp["department"] = employee.department
#       emp["salary"] = employee.salary
#       emp["email"] = employee.email

#       return {
#         "message" : "Employee updated!",
#         "employee" : emp
#       }
  
#   return HTTPException(
#     status_code=404,
#     detail="Employee Not Found!"
#   )

# # Path Parameter inside {}
# @app.delete("/employee/{employee_id}")
# def delete_employee(employee_id:int):
#   for index, emp in enumerate(employees):
#     if emp["id"] == employee_id:
#       del_emp = employees.pop(index) 

#       return {
#         "message": "Employee deleted",
#         "employee": del_emp
#       }
#   raise HTTPException(
#     status_code=404,
#     detail='Employee Not Found'
#   )

# @app.get("/employees/search") # Query and optinal parameters
# def search_employees(department: str = None):
#   result = []

#   if department == None:
#     return employees
#   for employee in employees:
#     if employee["department"].lower() == department.lower():
#       result.append(employee)

#   return result
