from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
import uuid


class QuizQuestionResponse(BaseModel):
    id: uuid.UUID
    question_text: str
    options: List[str]
    order: int
    
    class Config:
        from_attributes = True


class QuizResponse(BaseModel):
    id: uuid.UUID
    title: str
    description: Optional[str] = None
    topic: Optional[str] = None
    difficulty: Optional[str] = None
    xp_reward: int = 50
    questions: List[QuizQuestionResponse] = []
    
    class Config:
        from_attributes = True


class QuizSubmit(BaseModel):
    quiz_id: uuid.UUID
    answers: Dict[str, int] = Field(..., description="Map of question_id to answer index")


class QuizResultResponse(BaseModel):
    id: uuid.UUID
    quiz_id: uuid.UUID
    score: float
    total_questions: int
    correct_answers: int
    time_spent_seconds: Optional[int] = None
    completed_at: datetime
    xp_earned: int = 0
    level_up: bool = False
    
    class Config:
        from_attributes = True
