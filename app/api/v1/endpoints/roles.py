from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud
from app.models import employee as employee_model
from app.schemas import role as role_schema
from app.api import deps

router = APIRouter()

@router.post("/", response_model=role_schema.Role)
def create_role(
    role_in: role_schema.RoleCreate,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
):
    """
    Create new role.
    """
    return crud.role.create(db=db, obj_in=role_in)

@router.get("/", response_model=List[role_schema.Role])
def read_roles(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
):
    """
    Retrieve roles.
    """
    return crud.role.get_multi(db, skip=skip, limit=limit)

@router.get("/{role_id}", response_model=role_schema.Role)
def read_role_by_id(
    role_id: str,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get a specific role by ID.
    """
    role = crud.role.get(db=db, id=role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    return role

@router.put("/{role_id}", response_model=role_schema.Role)
def update_role(
    *,
    db: Session = Depends(deps.get_db),
    role_id: str,
    role_in: role_schema.RoleUpdate,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a role.
    """
    role = crud.role.get(db=db, id=role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    role = crud.role.update(db=db, db_obj=role, obj_in=role_in)
    return role

@router.delete("/{role_id}", response_model=role_schema.Role)
def delete_role(
    *,
    db: Session = Depends(deps.get_db),
    role_id: str,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a role.
    """
    role = crud.role.get(db=db, id=role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")
    role = crud.role.remove(db=db, id=role_id)
    return role