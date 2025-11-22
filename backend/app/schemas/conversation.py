from pydantic import BaseModel, field_validator
from typing import Optional, List
from datetime import datetime
import uuid


class MessageCreate(BaseModel):
    content: str


class MessageResponse(BaseModel):
    id: uuid.UUID
    conversation_id: uuid.UUID
    role: str
    content: str
    mood_score: Optional[float] = None
    intent: Optional[str] = None
    xp_awarded: int = 0
    created_at: datetime
    
    @field_validator('mood_score', mode='before')
    @classmethod
    def parse_mood_score(cls, v):
        if v is None or v == '':
            return None
        if isinstance(v, str):
            try:
                return float(v)
            except (ValueError, TypeError):
                return None
        return float(v) if v is not None else None
    
    @field_validator('xp_awarded', mode='before')
    @classmethod
    def parse_xp_awarded(cls, v):
        if v is None or v == '':
            return 0
        if isinstance(v, str):
            try:
                return int(v)
            except (ValueError, TypeError):
                return 0
        return int(v) if v is not None else 0
    
    class Config:
        from_attributes = True


class ConversationCreate(BaseModel):
    title: Optional[str] = None
    context_type: Optional[str] = None  # psychology, learning, career


class ConversationResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    title: Optional[str]
    context_type: Optional[str]
    created_at: datetime
    updated_at: datetime
    messages: List[MessageResponse] = []
    
    class Config:
        from_attributes = True


class ChatResponse(BaseModel):
    message: MessageResponse  # AI response
    user_message: Optional[MessageResponse] = None  # User message that was sent
    conversation: ConversationResponse
    user_xp: Optional[int] = None
    level_up: bool = False

