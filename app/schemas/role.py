from pydantic import BaseModel, UUID4
from typing import Optional, List
from .permission import Permission

class RoleBase(BaseModel):
    role_name: str
    description: Optional[str] = None
class RoleCreate(RoleBase): pass
class RoleUpdate(RoleBase): pass
class Role(RoleBase):
    id: UUID4
    permissions: List[Permission] = []
    class Config: from_attributes = True