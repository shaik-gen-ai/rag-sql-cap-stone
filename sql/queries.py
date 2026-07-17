from sqlalchemy import text
from sql.db import SessionLocal


def get_order_status(order_id):

    session = SessionLocal()

    query = text(
        """
        SELECT order_id, delivery_status, delivery_date
        FROM orders
        WHERE order_id = :order_id
        """
    )

    result = session.execute(
        query,
        {"order_id": order_id}
    ).fetchone()

    session.close()

    return result