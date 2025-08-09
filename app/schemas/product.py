from pydantic import BaseModel, UUID4
from typing import Optional, List

class ProductVariantBase(BaseModel):
    size: Optional[str] = None
    color: Optional[str] = None
    stock_quantity: int = 0
class ProductVariantCreate(ProductVariantBase):
    product_id: UUID4
    warehouse_id: UUID4
class ProductVariantUpdate(ProductVariantBase): pass
class ProductVariant(ProductVariantBase):
    id: UUID4
    class Config: orm_mode = True

class ProductBase(BaseModel):
    name: str
    sku: str
    category: Optional[str] = None
    price: float
    description: Optional[str] = None
class ProductCreate(ProductBase): pass
class ProductUpdate(ProductBase): pass
class Product(ProductBase):
    id: UUID4
    variants: List[ProductVariant] = []
    class Config: from_attributes = True