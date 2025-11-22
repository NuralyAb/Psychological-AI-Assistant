from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, date
import uuid


class UserXPResponse(BaseModel):
    total_xp: int
    current_level: int
    streak_days: int
    last_active_date: Optional[date] = None
    xp_to_next_level: int
    level_progress_percent: float
    
    class Config:
        from_attributes = True


class BadgeResponse(BaseModel):
    id: uuid.UUID
    badge_type: str
    badge_name: str
    earned_at: datetime
    
    class Config:
        from_attributes = True


class LevelInfo(BaseModel):
    current_level: int
    total_xp: int
    xp_for_current_level: int
    xp_for_next_level: int
    xp_to_next_level: int
    progress_percent: float

