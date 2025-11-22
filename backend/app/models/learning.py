from sqlalchemy import Column, String, Integer, Boolean, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.core.database import Base, ID_TYPE, ID_DEFAULT


class LearningContent(Base):
    __tablename__ = "learning_content"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    title = Column(String(255), nullable=False)
    content = Column(String, nullable=False)
    content_type = Column(String(50))  # article, video, regulation
    topic = Column(String(100))
    difficulty = Column(String(20))
    xp_reward = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class UserLearningProgress(Base):
    __tablename__ = "user_learning_progress"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    user_id = Column(ID_TYPE, ForeignKey("users.id"), nullable=False, index=True)
    content_id = Column(ID_TYPE, ForeignKey("learning_content.id"), nullable=False, index=True)
    progress_percent = Column(Integer, default=0)
    completed_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User", backref="learning_progress")
    content = relationship("LearningContent", backref="user_progress")

