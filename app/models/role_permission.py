# app/models/role_permission.py
import uuid
from sqlalchemy import Column, ForeignKey, Text, Table
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy.orm import relationship
from app.db.base_class import Base

role_permissions = Table(
    'role_permissions', Base.metadata,
    Column('role_id', pgUUID(as_uuid=True), ForeignKey('roles.id'), primary_key=True),
    Column('permission_id', pgUUID(as_uuid=True), ForeignKey('permissions.id'), primary_key=True)
)

class Permission(Base):
    __tablename__ = 'permissions'
    id = Column(pgUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(Text, unique=True, nullable=False)
    description = Column(Text)

class Role(Base):
    __tablename__ = 'roles'
    id = Column(pgUUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    role_name = Column(Text, unique=True, nullable=False)
    description = Column(Text)
    employees = relationship("Employee", back_populates="role")
    permissions = relationship("Permission", secondary=role_permissions, backref="roles")