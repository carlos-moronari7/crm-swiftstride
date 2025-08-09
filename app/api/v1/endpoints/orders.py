from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud
from app.models import employee as employee_model
from app.schemas import order as order_schema
from app.api import deps

router = APIRouter()

@router.post("/", response_model=order_schema.Order)
def create_order(
    order_in: order_schema.OrderCreate,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create a new order.
    """
    try:
        return crud.order.create_with_items(db=db, obj_in=order_in)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[order_schema.Order])
def read_orders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve orders.
    """
    orders = crud.order.get_multi(db, skip=skip, limit=limit)
    return orders

@router.get("/{order_id}", response_model=order_schema.Order)
def read_order_by_id(
    order_id: str,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get a specific order by ID.
    """
    order = crud.order.get(db=db, id=order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.put("/{order_id}", response_model=order_schema.Order)
def update_order(
    *,
    db: Session = Depends(deps.get_db),
    order_id: str,
    order_in: order_schema.OrderUpdate,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an order. (e.g., for changing status from 'pending' to 'shipped').
    """
    order = crud.order.get(db=db, id=order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order = crud.order.update(db=db, db_obj=order, obj_in=order_in)
    return order

@router.delete("/{order_id}", response_model=order_schema.Order)
def delete_order(
    *,
    db: Session = Depends(deps.get_db),
    order_id: str,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an order.
    Note: In a real system, you might prefer to change status to 'canceled'.
    """
    order = crud.order.get(db=db, id=order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order = crud.order.remove(db=db, id=order_id)
    return order