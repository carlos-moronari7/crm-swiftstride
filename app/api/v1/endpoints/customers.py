from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud
from app.models import employee as employee_model
from app.schemas import customer as customer_schema
from app.api import deps

router = APIRouter()

@router.post("/", response_model=customer_schema.Customer)
def create_customer(
    customer_in: customer_schema.CustomerCreate,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user)
):
    """
    Create a new customer.
    """
    return crud.customer.create(db=db, obj_in=customer_in)


@router.get("/", response_model=List[customer_schema.Customer])
def read_customers(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve customers.
    """
    customers = crud.customer.get_multi(db, skip=skip, limit=limit)
    return customers

@router.get("/{customer_id}", response_model=customer_schema.Customer)
def read_customer_by_id(
    customer_id: str,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get a specific customer by ID.
    """
    customer = crud.customer.get(db=db, id=customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@router.put("/{customer_id}", response_model=customer_schema.Customer)
def update_customer(
    *,
    db: Session = Depends(deps.get_db),
    customer_id: str,
    customer_in: customer_schema.CustomerUpdate,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a customer.
    """
    customer = crud.customer.get(db=db, id=customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    customer = crud.customer.update(db=db, db_obj=customer, obj_in=customer_in)
    return customer

@router.delete("/{customer_id}", response_model=customer_schema.Customer)
def delete_customer(
    *,
    db: Session = Depends(deps.get_db),
    customer_id: str,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a customer.
    """
    customer = crud.customer.get(db=db, id=customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    customer = crud.customer.remove(db=db, id=customer_id)
    return customer