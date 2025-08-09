from pydantic import BaseModel, UUID4
from typing import Optional

class PermissionBase(BaseModel):
    name: str
    description: Optional[str] = None
class PermissionCreate(PermissionBase): pass
class PermissionUpdate(PermissionBase): pass
class Permission(PermissionBase):
    id: UUID4
    class Config: from_attributes = True