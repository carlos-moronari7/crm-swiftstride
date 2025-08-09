from fastapi import APIRouter
from app.api.v1.endpoints import login, employees, products, orders, customers, roles

api_router = APIRouter()
api_router.include_router(login.router, tags=["Login"])
api_router.include_router(employees.router, prefix="/employees", tags=["Employees"])
api_router.include_router(roles.router, prefix="/roles", tags=["Roles"])
api_router.include_router(customers.router, prefix="/customers", tags=["Customers"])
api_router.include_router(products.router, prefix="/products", tags=["Products"])
api_router.include_router(orders.router, prefix="/orders", tags=["Orders"])