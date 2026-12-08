from sqlalchemy import Column, String, Integer

from app.db.session import Base

class Employee(Base):
  __tablename__ = "employees"
  id = Column(Integer, primary_key=True, index=True)
  name = Column(String)
  email = Column(String, unique=True)
  department = Column(String)
  salary = Column(Integer)
  address = Column(String, nullable=True)