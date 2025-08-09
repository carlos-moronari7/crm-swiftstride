# This file imports all the models so that Base has them registered
# and Alembic can find them.
from app.db.base_class import Base
from app.models.customer import Customer
from app.models.employee import Employee
from app.models.order import Order, OrderItem
from app.models.product import Product, ProductVariant, Warehouse
from app.models.role_permission import Permission, Role, role_permissions