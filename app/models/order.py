import uuid
from sqlalchemy import Column, ForeignKey, Integer, Numeric, Text, TIMESTAMP
from sqlalchemy.dialects.postgresql import JSONB, UUID as pgUUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base_class import Base

class Order(Base):
    __tablename__ = 'orders'
    id = Column(pgUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    customer_id = Column(pgUUID(as_uuid=True), ForeignKey('customers.id'))
    order_date = Column(TIMESTAMP, server_default=func.now())
    status = Column(Text, default='pending')
    total_amount = Column(Numeric(12, 2))
    shipping_address = Column(JSONB)
    billing_address = Column(JSONB)
    items = relationship("OrderItem", back_populates="order")
    customer = relationship("Customer", back_populates="orders")

class OrderItem(Base):
    __tablename__ = 'order_items'
    id = Column(pgUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_id = Column(pgUUID(as_uuid=True), ForeignKey('orders.id'), nullable=False)
    product_variant_id = Column(pgUUID(as_uuid=True), ForeignKey('product_variants.id'))
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)
    total_price = Column(Numeric(12, 2), nullable=False)
    order = relationship("Order", back_populates="items")
    product_variant = relationship("ProductVariant")