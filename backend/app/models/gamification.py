from sqlalchemy import Column, String, Integer, Date, DateTime, ForeignKey, func, UniqueConstraint
from sqlalchemy.orm import relationship
from app.core.database import Base, ID_TYPE, ID_DEFAULT


class UserXP(Base):
    __tablename__ = "user_xp"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    user_id = Column(ID_TYPE, ForeignKey("users.id"), unique=True, nullable=False, index=True)
    total_xp = Column(Integer, default=0)
    current_level = Column(Integer, default=1)
    streak_days = Column(Integer, default=0)
    last_active_date = Column(Date)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    user = relationship("User", backref="xp_data")


class UserBadge(Base):
    __tablename__ = "user_badges"
    __table_args__ = (UniqueConstraint('user_id', 'badge_type', name='unique_user_badge'),)
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    user_id = Column(ID_TYPE, ForeignKey("users.id"), nullable=False, index=True)
    badge_type = Column(String(50), nullable=False)
    badge_name = Column(String(100), nullable=False)
    earned_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User", backref="badges")

