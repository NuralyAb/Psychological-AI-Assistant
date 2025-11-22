from sqlalchemy import Column, String, Float, Boolean, DateTime, ForeignKey, func, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base, ID_TYPE, ID_DEFAULT

# Use JSONB for PostgreSQL, JSON for SQLite
from app.core.config import settings

if settings.DATABASE_URL.startswith("sqlite"):
    JSON_TYPE = JSON
else:
    try:
        from sqlalchemy.dialects.postgresql import JSONB
        JSON_TYPE = JSONB
    except ImportError:
        JSON_TYPE = JSON


class MoodTracking(Base):
    __tablename__ = "mood_tracking"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    user_id = Column(ID_TYPE, ForeignKey("users.id"), nullable=False, index=True)
    mood_score = Column(String, nullable=False)  # -1 to 1, store as string
    sentiment = Column(String(50))  # positive, neutral, negative
    factors = Column(JSON_TYPE, nullable=True)  # JSON object with factors
    is_anonymous = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    user = relationship("User", backref="mood_tracking")


class RiskAnalytics(Base):
    __tablename__ = "risk_analytics"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    user_id_hash = Column(String(64), index=True)  # Hashed user ID for anonymity
    department = Column(String(100), index=True)
    risk_score = Column(String, nullable=False)  # 0-1, store as string
    factors = Column(JSON_TYPE, nullable=True)  # JSON object with risk factors
    calculated_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)

