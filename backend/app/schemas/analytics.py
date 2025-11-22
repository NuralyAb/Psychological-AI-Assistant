from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime
import uuid


class MoodTrackingCreate(BaseModel):
    mood_score: float  # -1 to 1
    sentiment: Optional[str] = None
    factors: Optional[Dict[str, Any]] = None


class RiskAnalyticsResponse(BaseModel):
    department: str
    risk_score: float
    risk_level: str  # low, medium, high
    factors: Dict[str, Any]
    employee_count: int
    calculated_at: datetime
    
    class Config:
        from_attributes = True


class HRDashboardResponse(BaseModel):
    total_users: int
    active_users_today: int
    average_mood_score: float
    risk_analytics: List[RiskAnalyticsResponse]
    top_departments_by_activity: List[Dict[str, Any]]
    learning_statistics: Dict[str, Any]
    gamification_stats: Dict[str, Any]

