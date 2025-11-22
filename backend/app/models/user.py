from sqlalchemy import Column, String, Boolean, Date, DateTime, func
import uuid
from app.core.database import Base, ID_TYPE, ID_DEFAULT
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from uuid import UUID as UUIDType


class User(Base):
    __tablename__ = "users"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    department = Column(String(100))
    position = Column(String(100))
    hire_date = Column(Date)
    role = Column(String(50), default="employee")  # employee, hr, admin
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

