from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app import crud
from app.models import employee as employee_model
from app.schemas import product as product_schema
from app.core.storage import storage_client
from app.api import deps

router = APIRouter()

@router.post("/", response_model=product_schema.Product)
def create_product(
    product_in: product_schema.ProductCreate, 
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
):
    return crud.product.create(db=db, obj_in=product_in)

@router.get("/", response_model=List[product_schema.Product])
def read_products(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
):
    return crud.product.get_multi(db, skip=skip, limit=limit)

@router.get("/{product_id}", response_model=product_schema.Product)
def read_product_by_id(
    product_id: str,
    db: Session = Depends(deps.get_db),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get a specific product by ID.
    """
    product = crud.product.get(db=db, id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.put("/{product_id}", response_model=product_schema.Product)
def update_product(
    *,
    db: Session = Depends(deps.get_db),
    product_id: str,
    product_in: product_schema.ProductUpdate,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update a product.
    """
    product = crud.product.get(db=db, id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    product = crud.product.update(db=db, db_obj=product, obj_in=product_in)
    return product

@router.delete("/{product_id}", response_model=product_schema.Product)
def delete_product(
    *,
    db: Session = Depends(deps.get_db),
    product_id: str,
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a product.
    """
    product = crud.product.get(db=db, id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    product = crud.product.remove(db=db, id=product_id)
    return product

@router.post("/{product_id}/upload-image/", response_model=product_schema.Product)
def upload_product_image(
    product_id: str,
    db: Session = Depends(deps.get_db),
    file: UploadFile = File(...),
    current_user: employee_model.Employee = Depends(deps.get_current_active_user),
) -> Any:
    product = crud.product.get(db=db, id=product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    try:
        file_name = f"{product.id}-{file.filename}"
        
        object_name = storage_client.upload_file(
            file_data=file.file,
            file_name=file_name,
            content_type=file.content_type
        )
        
        product_update = product_schema.ProductUpdate(image_url=object_name)
        updated_product = crud.product.update(db=db, db_obj=product, obj_in=product_update)
        return updated_product

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to upload file: {e}")