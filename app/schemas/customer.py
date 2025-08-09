from pydantic import BaseModel, EmailStr, UUID4
from typing import Optional

class CustomerBase(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str
    phone: Optional[str] = None
    address: Optional[dict] = None
class CustomerCreate(CustomerBase): pass
class CustomerUpdate(CustomerBase): pass
class Customer(CustomerBase):
    id: UUID4
    class Config: from_attributes = True