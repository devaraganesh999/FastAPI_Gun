from sqlalchemy.orm import Session
from app.services.employee_service import get_employee_service, create_employee_service

def get_employee_controller(db:Session, page:int, limit:int, sort_by: str, order:str, department: str, search:str):
  return get_employee_service(db, page, limit, sort_by, order, department, search)

def create_employee_controller(db:Session, employee_data):
  return create_employee_service(db, employee_data.model_dump())