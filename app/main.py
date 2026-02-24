from fastapi import FastAPI
from app.database.base import Base
from app.database.connection import engine
from app.routers import auth_router, product_router
from app.routers import order_router
from app.core.middleware import AppMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory Management for Retail Stores")
app.add_middleware(AppMiddleware)

app.include_router(auth_router.router)
app.include_router(product_router.router)
app.include_router(order_router.router)
