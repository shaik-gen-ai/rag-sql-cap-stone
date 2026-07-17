from sql.db import SessionLocal

from sql.models import (
    Order,
    Complaint,
    ChatAudit
)

from backend.logger import logger

# ---------------------------------------------------
# Order Status Service
# ---------------------------------------------------

def fetch_order_status(order_id: str):

    session = SessionLocal()

    try:

        logger.info(
            f"Fetching Order Status | "
            f"Order={order_id}"
        )

        order = session.query(Order).filter(
            Order.order_id == order_id
        ).first()

        if not order:

            return "Order not found"

        return (
            f"Order ID: {order.order_id}\n"
            f"Equipment: {order.equipment_name}\n"
            f"Status: {order.delivery_status}\n"
            f"Delivery Date: {order.delivery_date}"
        )

    except Exception as e:

        logger.exception(
            f"Order Fetch Failed: {str(e)}"
        )

        return (
            f"SQL Service Error: {str(e)}"
        )

    finally:

        session.close()

# ---------------------------------------------------
# Complaint Status Service
# ---------------------------------------------------

def fetch_complaint_status(ticket_id: str):

    session = SessionLocal()

    try:

        complaint = session.query(Complaint).filter(
            Complaint.ticket_id == ticket_id
        ).first()

        if not complaint:

            return "Complaint not found"

        return (
            f"Ticket ID: {complaint.ticket_id}\n"
            f"Issue: {complaint.issue}\n"
            f"Status: {complaint.status}"
        )

    except Exception as e:

        logger.exception(
            f"Complaint Fetch Failed: {str(e)}"
        )

        return (
            f"Complaint Service Error: {str(e)}"
        )

    finally:

        session.close()

# ---------------------------------------------------
# Audit Logging Service
# ---------------------------------------------------

def log_chat_audit(
    user_email,
    query,
    tool_used,
    datasource,
    latency,
    intent,
    response
):

    session = SessionLocal()

    try:

        audit = ChatAudit(

            user_email=user_email,

            query=query,

            tool_used=tool_used,

            datasource=datasource,

            latency=str(latency),

            intent=intent,

            response=response
        )

        session.add(audit)

        session.commit()

        logger.info(
            "Audit Log Inserted"
        )

    except Exception as e:

        logger.exception(
            f"Audit Logging Failed: {str(e)}"
        )

    finally:

        session.close()