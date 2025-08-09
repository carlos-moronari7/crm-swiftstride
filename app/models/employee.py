import uuid
from sqlalchemy import Column, String, Date, Numeric, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Employee(Base):
    __tablename__ = 'employees'
    id = Column(pgUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(Text, nullable=False)
    phone = Column(String)
    role_id = Column(pgUUID(as_uuid=True), ForeignKey("roles.id"))
    hire_date = Column(Date)
    salary = Column(Numeric(12, 2))
    status = Column(Text, default='active')
    role = relationship("Role", back_populates="employees")