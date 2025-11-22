from sqlalchemy import Column, String, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.core.database import Base, ID_TYPE, ID_DEFAULT


class Conversation(Base):
    __tablename__ = "conversations"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    user_id = Column(ID_TYPE, ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(255))
    context_type = Column(String(50))  # psychology, learning, career
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan")
    user = relationship("User", backref="conversations")


class Message(Base):
    __tablename__ = "messages"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    conversation_id = Column(ID_TYPE, ForeignKey("conversations.id"), nullable=False, index=True)
    role = Column(String(20), nullable=False)  # user or assistant
    content = Column(String, nullable=False)
    mood_score = Column(String, nullable=True)  # Store as string, parse as float
    intent = Column(String(50), nullable=True)
    xp_awarded = Column(String, default="0", nullable=True)  # Store as string
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # Relationships
    conversation = relationship("Conversation", back_populates="messages")

