from fastapi import HTTPException
from app.models.order_model import Order
from app.core.logging_config import logger


class OrderService:

    def __init__(self, repo, product_repo):
        self.repo = repo
        self.product_repo = product_repo

    # ---------------------------
    # Create Order
    # ---------------------------
    def create_order(self, user, order_data):

        logger.info(
            f"User {user.username} attempting to place order "
            f"for product_id={order_data.product_id} "
            f"quantity={order_data.quantity}"
        )

        product = self.product_repo.get_by_id(order_data.product_id)

        if not product:
            logger.warning(
                f"Order failed - Product not found (ID: {order_data.product_id})"
            )
            raise HTTPException(status_code=404, detail="Product not found")

        if product.quantity < order_data.quantity:
            logger.warning(
                f"Order failed - Insufficient stock for product {product.name}. "
                f"Requested={order_data.quantity}, Available={product.quantity}"
            )
            raise HTTPException(status_code=400, detail="Not enough stock")

        total_price = product.price * order_data.quantity

        # Reduce stock
        product.quantity -= order_data.quantity

        order = Order(
            user_id=user.id,
            product_id=product.id,
            quantity=order_data.quantity,
            total_price=total_price
        )

        created_order = self.repo.create(order)

        logger.info(
            f"Order created successfully | OrderID={created_order.id} | "
            f"User={user.username} | Product={product.name} | "
            f"Total={total_price}"
        )

        return created_order

    # ---------------------------
    # Get Order
    # ---------------------------
    def get_order(self, order_id):

        logger.info(f"Fetching order ID: {order_id}")

        order = self.repo.get_by_id(order_id)

        if not order:
            logger.warning(f"Order not found (ID: {order_id})")

        return order

    def get_user_orders(self, user):

        logger.info(f"Fetching orders for user: {user.username}")

        return self.repo.get_by_user(user.id)

    # ---------------------------
    # Cancel Order
    # ---------------------------
    def cancel_order(self, order_id):

        logger.info(f"Cancel attempt for order ID: {order_id}")

        order = self.repo.get_by_id(order_id)

        if not order:
            logger.warning(f"Cancel failed - Order not found (ID: {order_id})")
            raise HTTPException(status_code=404, detail="Order not found")

        if order.status == "cancelled":
            logger.warning(
                f"Cancel failed - Order already cancelled (ID: {order_id})"
            )
            raise HTTPException(status_code=400, detail="Order already cancelled")

        # Restore stock
        product = self.product_repo.get_by_id(order.product_id)
        if product:
            product.quantity += order.quantity

        order.status = "cancelled"

        updated_order = self.repo.update(order)

        logger.info(
            f"Order cancelled successfully | OrderID={order.id} | "
            f"Stock restored for product_id={order.product_id}"
        )

        return updated_order