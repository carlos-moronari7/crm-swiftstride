from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud
from app.models import employee as employee_model
from app.schemas import employee as employee_schema
from app.api import deps

router = APIRouter()

@router.post("/", response_model=employee_schema.Employee)
def create_employee(
    *,
    db: Session = Depends(deps.get_db),
    employee_in: employee_schema.EmployeeCreate,
) -> Any:
    """
    Create new employee.
    Note: In a production system, this should be restricted to admins.
    """
    user = crud.employee.get_by_email(db, email=employee_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )
    user = crud.employee.create(db=db, obj_in=employee_in)
    return user

@router.get("/", response_model=List[employee_schema.Employee])
def read_employees(
    db: Session = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve employees.
    """
    employees = crud.employee.get_multi(db, skip=skip, limit=limit)
    return employees

@router.get("/me", response_model=employee_schema.Employee)
def read_user_me(
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get current user.
    """
    return current_user

@router.get("/{employee_id}", response_model=employee_schema.Employee)
def read_employee_by_id(
    employee_id: str,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get a specific employee by ID.
    """
    employee = crud.employee.get(db=db, id=employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

@router.put("/{employee_id}", response_model=employee_schema.Employee)
def update_employee(
    *,
    db: Session = Depends(deps.get_db),
    employee_id: str,
    employee_in: employee_schema.EmployeeUpdate,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an employee.
    """
    employee = crud.employee.get(db=db, id=employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    employee = crud.employee.update(db=db, db_obj=employee, obj_in=employee_in)
    return employee

@router.delete("/{employee_id}", response_model=employee_schema.Employee)
def delete_employee(
    *,
    db: Session = Depends(deps.get_db),
    employee_id: str,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an employee.
    """
    employee = crud.employee.get(db=db, id=employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    employee = crud.employee.remove(db=db, id=employee_id)
    return employee