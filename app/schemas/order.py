from pydantic import BaseModel, UUID4
from typing import List, Optional
from datetime import datetime

class OrderItemBase(BaseModel):
    product_variant_id: UUID4
    quantity: int
class OrderItemCreate(OrderItemBase): pass
class OrderItem(OrderItemBase):
    id: UUID4
    unit_price: float
    total_price: float
    class Config: from_attributes = True

class OrderBase(BaseModel):
    customer_id: UUID4
    shipping_address: dict
    billing_address: Optional[dict] = None
class OrderCreate(OrderBase):
    items: List[OrderItemCreate]
class OrderUpdate(BaseModel):
    status: Optional[str] = None
class Order(OrderBase):
    id: UUID4
    status: str
    order_date: datetime
    total_amount: Optional[float] = None
    items: List[OrderItem] = []
    class Config: from_attributes = True