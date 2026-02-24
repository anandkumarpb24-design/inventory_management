from fastapi import APIRouter, Depends,Query
from sqlalchemy.orm import Session
from app.database.connection import SessionLocal
from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService
from app.schemas.product_schema import ProductCreate,ProductUpdate
from app.core.dependencies import get_current_user,require_admin
from fastapi import HTTPException
router = APIRouter(prefix="/products", tags=["Products"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_product(product: ProductCreate, db: Session = Depends(get_db),current_user = Depends(require_admin)):
    service = ProductService(ProductRepository(db))
    return { "Message" : "Product Added" , "Product" : service.create_product(product) }

@router.get("/")
def list_products(db: Session = Depends(get_db),current_user = Depends(get_current_user)):
    service = ProductService(ProductRepository(db))
    return service.list_products()

@router.get("/search")
def search_products(
    search: str = Query(None),
    min_price: float = Query(None),
    max_price: float = Query(None),
    sort: str = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    service = ProductService(ProductRepository(db))

    return service.search_products(
        search,
        min_price,
        max_price,
        sort,
        page,
        limit
    )

@router.get("/{product_id}")
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    service = ProductService(ProductRepository(db))
    product = service.get_product(product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product

@router.put("/{product_id}")
def replace_product(
    product_id: int,
    product: ProductCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    service = ProductService(ProductRepository(db))
    updated = service.replace_product(product_id, product)

    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")

    return updated


@router.patch("/{product_id}")
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    service = ProductService(ProductRepository(db))
    updated = service.update_product(product_id, product)

    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")

    return updated


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    service = ProductService(ProductRepository(db))
    deleted = service.delete_product(product_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")

    return {"message": "Product deleted successfully"}

