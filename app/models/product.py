import uuid
from sqlalchemy import Column, Text, Numeric, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Warehouse(Base):
    __tablename__ = 'warehouses'
    id = Column(pgUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)
    address = Column(Text)
    city = Column(Text)
    state = Column(Text)
    zip = Column(Text)
    product_variants = relationship("ProductVariant", back_populates="warehouse")

class Product(Base):
    __tablename__ = 'products'
    id = Column(pgUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, nullable=False)
    category = Column(Text)
    sku = Column(Text, unique=True, nullable=False)
    description = Column(Text)
    price = Column(Numeric(10, 2), nullable=False)
    image_url = Column(Text)
    variants = relationship("ProductVariant", back_populates="product")

class ProductVariant(Base):
    __tablename__ = 'product_variants'
    id = Column(pgUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    product_id = Column(pgUUID(as_uuid=True), ForeignKey('products.id'), nullable=False)
    size = Column(Text)
    color = Column(Text)
    stock_quantity = Column(Integer, default=0)
    warehouse_id = Column(pgUUID(as_uuid=True), ForeignKey('warehouses.id'))
    product = relationship("Product", back_populates="variants")
    warehouse = relationship("Warehouse", back_populates="product_variants")