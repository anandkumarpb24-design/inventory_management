from app.models.product_model import Product

class ProductService:

    def __init__(self, repo):
        self.repo = repo

    def create_product(self, data):
        if data.quantity < 0:
            raise ValueError("Quantity cannot be negative")

        product = Product(**data.dict())
        return self.repo.create(product)

    def list_products(self):
        return self.repo.get_all()
    
    def get_product(self, product_id: int):
        return self.repo.get_by_id(product_id)
    
    def replace_product(self, product_id: int, product_data):
        return self.repo.replace(product_id, product_data)


    def update_product(self, product_id: int, product_data):
        return self.repo.update(product_id, product_data)

    def delete_product(self, product_id: int):
        return self.repo.delete(product_id)
    
    def search_products(
        self,
        search: str = None,
        min_price: float = None,
        max_price: float = None,
        sort: str = None,
        page: int = 1,
        limit: int = 10):
        return self.repo.search_products(
            search,
            min_price,
            max_price,
            sort,
            page,
            limit
        )
