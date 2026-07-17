from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    TIMESTAMP
)

from sqlalchemy.ext.declarative import declarative_base

from sqlalchemy.sql import func

Base = declarative_base()

# ---------------------------------------------------
# Users Table
# ---------------------------------------------------

class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True
    )

    client_id = Column(
        String(100),
        unique=True,
        nullable=False
    )

    email = Column(
        String(255),
        unique=True,
        nullable=False
    )

    password = Column(
        String(255),
        nullable=False
    )

    role = Column(
        String(50),
        default="customer"
    )

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )

# ---------------------------------------------------
# Orders Table
# ---------------------------------------------------

class Order(Base):

    __tablename__ = "orders"

    id = Column(
        Integer,
        primary_key=True
    )

    order_id = Column(
        String(100),
        unique=True,
        nullable=False
    )

    customer_id = Column(
        String(100),
        nullable=False
    )

    equipment_name = Column(
        String(255)
    )

    delivery_status = Column(
        String(100)
    )

    delivery_date = Column(
        Date
    )

# ---------------------------------------------------
# Complaints Table
# ---------------------------------------------------

class Complaint(Base):

    __tablename__ = "complaints"

    id = Column(
        Integer,
        primary_key=True
    )

    ticket_id = Column(
        String(100),
        unique=True,
        nullable=False
    )

    customer_id = Column(
        String(100),
        nullable=False
    )

    issue = Column(
        String(1000)
    )

    status = Column(
        String(100)
    )

# ---------------------------------------------------
# Audit Logging Table
# ---------------------------------------------------

class ChatAudit(Base):

    __tablename__ = "chat_audit"

    id = Column(
        Integer,
        primary_key=True
    )

    user_email = Column(
        String(255)
    )

    query = Column(
        String(5000)
    )

    tool_used = Column(
        String(255)
    )

    datasource = Column(
        String(100)
    )

    latency = Column(
        String(50)
    )

    timestamp = Column(
        TIMESTAMP,
        server_default=func.now()
    )
    intent = Column(
        String(255)
    )
    
    response = Column(
        String(5000)
    )