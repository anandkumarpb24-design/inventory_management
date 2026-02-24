from app.models.product_model import Product
from sqlalchemy import asc, desc

class ProductRepository:

    def __init__(self, db):
        self.db = db

    def create(self, product):
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def get_all(self):
        return self.db.query(Product).all()
    

    def get_by_id(self, product_id: int):
        return self.db.query(Product).filter(Product.id == product_id).first()
    
  
    def replace(self, product_id: int, product_data):
        product = self.get_by_id(product_id)

        if not product:
            return None

        # Full update: 
        product.name = product_data.name
        product.description = product_data.description
        product.price = product_data.price
        product.quantity = product_data.quantity

        self.db.commit()
        self.db.refresh(product)

        return product

 
    def update(self, product_id: int, product_data):
        product = self.get_by_id(product_id)

        if not product:
            return None

        update_data = product_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(product, key, value)

        self.db.commit()
        self.db.refresh(product)

        return product

  
    def delete(self, product_id: int):
        product = self.get_by_id(product_id)

        if not product:
            return False

        self.db.delete(product)
        self.db.commit()
        return True
    
    def search_products(
        self,
        search: str = None,
        min_price: float = None,
        max_price: float = None,
        sort: str = None,
        page: int = 1,
        limit: int = 10
    ):
        query = self.db.query(Product)

        # 🔍 Search by name
        if search:
            query = query.filter(Product.name.ilike(f"%{search}%"))

        # 💰 Price filter
        if min_price is not None:
            query = query.filter(Product.price >= min_price)

        if max_price is not None:
            query = query.filter(Product.price <= max_price)

        # 🔄 Sorting
        if sort == "price_asc":
            query = query.order_by(asc(Product.price))
        elif sort == "price_desc":
            query = query.order_by(desc(Product.price))

        # 📄 Pagination
        total = query.count()

        products = query.offset((page - 1) * limit).limit(limit).all()

        return {
            "total": total,
            "page": page,
            "limit": limit,
            "data": products
        }