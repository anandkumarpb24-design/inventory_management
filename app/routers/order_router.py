from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.repositories.order_repository import OrderRepository
from app.repositories.product_repository import ProductRepository
from app.services.order_service import OrderService
from app.schemas.order_schema import OrderCreate
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/orders", tags=["Orders"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------------------
# Create Order
# ---------------------------
@router.post("/")
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    service = OrderService(
        OrderRepository(db),
        ProductRepository(db)
    )

    return service.create_order(current_user, order)


# ---------------------------
# Get My Orders
# ---------------------------
@router.get("/")
def list_orders(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    service = OrderService(
        OrderRepository(db),
        ProductRepository(db)
    )

    return service.get_user_orders(current_user)


# ---------------------------
# Get Order by ID
# ---------------------------
@router.get("/{order_id}")
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    service = OrderService(
        OrderRepository(db),
        ProductRepository(db)
    )

    order = service.get_order(order_id)

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order


# ---------------------------
# Cancel Order
# ---------------------------
@router.patch("/{order_id}/cancel")
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    service = OrderService(
        OrderRepository(db),
        ProductRepository(db)
    )

    return service.cancel_order(order_id)
