from sqlalchemy import Column, String, Integer, Boolean, Float, DateTime, ForeignKey, func, JSON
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


class Quiz(Base):
    __tablename__ = "quizzes"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    title = Column(String(255), nullable=False)
    description = Column(String)
    topic = Column(String(100))  # KYC, AML, etc.
    difficulty = Column(String(20))  # easy, medium, hard
    xp_reward = Column(Integer, default=50)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    questions = relationship("QuizQuestion", back_populates="quiz", cascade="all, delete-orphan")
    results = relationship("QuizResult", back_populates="quiz")


class QuizQuestion(Base):
    __tablename__ = "quiz_questions"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    quiz_id = Column(ID_TYPE, ForeignKey("quizzes.id"), nullable=False, index=True)
    question_text = Column(String, nullable=False)
    options = Column(JSON_TYPE, nullable=False)  # Array of options (stored as JSON)
    correct_answer = Column(Integer, nullable=False)  # Index of correct answer
    explanation = Column(String)
    order = Column(Integer, default=0)
    
    # Relationships
    quiz = relationship("Quiz", back_populates="questions")


class QuizResult(Base):
    __tablename__ = "quiz_results"
    
    id = Column(ID_TYPE, primary_key=True, default=ID_DEFAULT)
    user_id = Column(ID_TYPE, ForeignKey("users.id"), nullable=False, index=True)
    quiz_id = Column(ID_TYPE, ForeignKey("quizzes.id"), nullable=False, index=True)
    score = Column(Float, nullable=False)  # Percentage
    total_questions = Column(Integer, nullable=False)
    correct_answers = Column(Integer, nullable=False)
    time_spent_seconds = Column(Integer)
    completed_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", backref="quiz_results")
    quiz = relationship("Quiz", back_populates="results")

