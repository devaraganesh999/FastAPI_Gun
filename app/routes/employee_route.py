from fastapi import APIRouter, Query, Depends
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.controllers.employee_controller import get_employee_controller, create_employee_controller
from app.schemas.employee_schema import EmployeeResponse, EmployeeRequest
from typing import Literal # For sorting, Literal helps to fix these columsn which to sort based on Literal["id","name","salary"]

router = APIRouter()

# pagination, sorting, filtering, searching, querying all will happens in the GET API
@router.get("/", response_model=list[EmployeeResponse])
def get_employee(page:int = Query(1,ge=1), limit:int = Query(2,ge=1, le=30),sort_by:Literal["id","name","salary"]="id",order:Literal["asc","desc"]="asc",department:str | None = None,search:str | None = None, db:Session=Depends(get_db)):
  return get_employee_controller(db, page, limit, sort_by, order, department, search)

@router.post("/")
def create_employee(employee:EmployeeRequest, db:Session=Depends(get_db)):
  return create_employee_controller(db,employee)