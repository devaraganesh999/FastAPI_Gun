#business logic curd operation

from sqlalchemy.orm import Session
from app.models.employee_model import Employee
from sqlalchemy import func

def get_employee_service(db:Session,page:int, limit:int, sort_by:str, order:str, department:str, search:str):
  # employee = db.query(Employee).all()
  # return employee
  # For pagination
  # skip = (page-1)*limit # skip first will be 0 next 2, next 4
  # employee = (db.query(Employee).offset(skip).limit(limit).all())
  # return employee

  # For pagination and sorting
  skip = (page-1)*limit

  query = db.query(Employee)
  sort_by = getattr(Employee, sort_by)

  # sorting
  if order == "desc":
    query = query.order_by(sort_by.desc())
  else:
    query = query.order_by(sort_by.asc())

  # filtering
  if department:
    query = query.filter(func.lower(Employee.department) == department.lower())

  # Searching
  if search:
    query = query.filter(Employee.name.ilike(f"%{search}%"))

  employee = (query.offset(skip).limit(limit).all())
  return employee





def create_employee_service(db:Session, employee_data:dict):
  new_employee = Employee(**employee_data)
  db.add(new_employee)
  db.commit()
  db.refresh(new_employee)
  return {
    "message":"Employee Created Successfully",
    "employee":new_employee
  }