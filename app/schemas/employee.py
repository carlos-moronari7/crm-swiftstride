from pydantic import BaseModel, EmailStr, UUID4
from typing import Optional
from .role import Role

class EmployeeBase(BaseModel):
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    status: Optional[str] = 'active'
class EmployeeCreate(EmployeeBase):
    email: EmailStr
    password: str
    first_name: str
    last_name: str
    role_id: Optional[UUID4] = None
class EmployeeUpdate(BaseModel):
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    role_id: Optional[UUID4] = None
class Employee(EmployeeBase):
    id: UUID4
    role: Optional[Role] = None
    class Config: from_attributes = True