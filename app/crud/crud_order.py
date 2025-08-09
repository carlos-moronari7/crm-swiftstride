from sqlalchemy.orm import Session
from app.crud.base import CRUDBase
from app.models.order import Order, OrderItem
from app.models.product import ProductVariant
from app.schemas.order import OrderCreate, OrderUpdate

class CRUDOrder(CRUDBase[Order, OrderCreate, OrderUpdate]):
    def create_with_items(self, db: Session, *, obj_in: OrderCreate) -> Order:
        db_order = Order(
            customer_id=obj_in.customer_id,
            shipping_address=obj_in.shipping_address,
            billing_address=obj_in.billing_address,
            status="pending"
        )
        db.add(db_order)
        db.commit()

        total_amount = 0
        for item_in in obj_in.items:
            variant = db.query(ProductVariant).filter(ProductVariant.id == item_in.product_variant_id).first()
            if not variant or variant.stock_quantity < item_in.quantity:
                raise ValueError(f"Not enough stock for variant {item_in.product_variant_id}")
            
            variant.stock_quantity -= item_in.quantity
            
            unit_price = variant.product.price
            total_price = unit_price * item_in.quantity
            total_amount += total_price

            db_item = OrderItem(
                order_id=db_order.id,
                product_variant_id=item_in.product_variant_id,
                quantity=item_in.quantity,
                unit_price=unit_price,
                total_price=total_price,
            )
            db.add(db_item)
        
        db_order.total_amount = total_amount
        db.commit()
        db.refresh(db_order)
        return db_order

order = CRUDOrder(Order)