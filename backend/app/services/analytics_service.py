from typing import Dict, List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from datetime import datetime, timedelta
from app.models.analytics import MoodTracking, RiskAnalytics
from app.models.user import User
from app.models.conversation import Message, Conversation
from app.models.quiz import QuizResult
from app.models.learning import UserLearningProgress
from app.models.gamification import UserXP
from app.services.ai_service import AIService
import hashlib
import json


class AnalyticsService:
    """Service for HR analytics and risk assessment"""
    
    def __init__(self):
        self.ai_service = AIService()
    
    async def track_mood(
        self,
        db: AsyncSession,
        user_id: str,
        mood_score: float,
        sentiment: Optional[str] = None,
        factors: Optional[Dict] = None
    ) -> MoodTracking:
        """Track user mood"""
        mood_tracking = MoodTracking(
            user_id=user_id,
            mood_score=str(mood_score),
            sentiment=sentiment or self._classify_sentiment(mood_score),
            factors=factors or {}
        )
        db.add(mood_tracking)
        await db.commit()
        await db.refresh(mood_tracking)
        return mood_tracking
    
    def _classify_sentiment(self, mood_score: float) -> str:
        """Classify sentiment from mood score"""
        if mood_score > 0.3:
            return "positive"
        elif mood_score < -0.3:
            return "negative"
        return "neutral"
    
    async def calculate_risk_score(
        self,
        db: AsyncSession,
        user_id: str,
        days_lookback: int = 30
    ) -> Dict:
        """
        Calculate risk of employee turnover
        Returns risk score (0-1) and factors
        """
        cutoff_date = datetime.utcnow() - timedelta(days=days_lookback)
        
        factors = {}
        risk_score = 0.0
        
        # Factor 1: Activity decline (weight: 0.3)
        # Compare recent activity vs older activity
        recent_cutoff = datetime.utcnow() - timedelta(days=7)
        
        # Recent messages
        recent_msg_result = await db.execute(
            select(func.count(Message.id)).join(Conversation).where(
                and_(
                    Message.conversation.has(user_id=user_id),
                    Message.role == "user",
                    Message.created_at >= recent_cutoff
                )
            )
        )
        recent_messages = recent_msg_result.scalar() or 0
        
        # Older messages
        older_msg_result = await db.execute(
            select(func.count(Message.id)).join(Conversation).where(
                and_(
                    Message.conversation.has(user_id=user_id),
                    Message.role == "user",
                    Message.created_at >= cutoff_date,
                    Message.created_at < recent_cutoff
                )
            )
        )
        older_messages = older_msg_result.scalar() or 0
        
        if older_messages > 0:
            activity_ratio = recent_messages / (older_messages / 3)  # Normalize to 7-day periods
            if activity_ratio < 0.5:
                activity_risk = min(1.0, (0.5 - activity_ratio) * 2)
                factors["activity_decline"] = activity_risk
                risk_score += activity_risk * 0.3
        
        # Factor 2: Negative mood (weight: 0.4)
        mood_result = await db.execute(
            select(MoodTracking.mood_score).where(
                and_(
                    MoodTracking.user_id == user_id,
                    MoodTracking.created_at >= cutoff_date
                )
            ).order_by(MoodTracking.created_at.desc()).limit(10)
        )
        mood_scores = [float(score[0]) for score in mood_result.fetchall() if score[0]]
        
        if mood_scores:
            avg_mood = sum(mood_scores) / len(mood_scores)
            if avg_mood < -0.2:
                mood_risk = min(1.0, abs(avg_mood))
                factors["negative_mood"] = mood_risk
                risk_score += mood_risk * 0.4
        
        # Factor 3: Low learning engagement (weight: 0.2)
        learning_result = await db.execute(
            select(func.count(UserLearningProgress.id)).where(
                and_(
                    UserLearningProgress.user_id == user_id,
                    UserLearningProgress.created_at >= cutoff_date
                )
            )
        )
        learning_count = learning_result.scalar() or 0
        
        if learning_count == 0:
            factors["low_learning"] = 1.0
            risk_score += 1.0 * 0.2
        
        # Factor 4: Long absence (weight: 0.1)
        last_active_result = await db.execute(
            select(func.max(Message.created_at)).join(Conversation).where(
                Message.conversation.has(user_id=user_id)
            )
        )
        last_active = last_active_result.scalar()
        
        if last_active:
            days_inactive = (datetime.utcnow() - last_active).days
            if days_inactive > 14:
                absence_risk = min(1.0, (days_inactive - 14) / 30)
                factors["long_absence"] = absence_risk
                risk_score += absence_risk * 0.1
        
        risk_score = min(1.0, risk_score)
        
        # Determine risk level
        if risk_score < 0.3:
            risk_level = "low"
        elif risk_score < 0.6:
            risk_level = "medium"
        else:
            risk_level = "high"
        
        return {
            "risk_score": risk_score,
            "risk_level": risk_level,
            "factors": factors
        }
    
    async def save_risk_analytics(
        self,
        db: AsyncSession,
        user_id: str,
        department: Optional[str],
        risk_data: Dict
    ) -> RiskAnalytics:
        """Save risk analytics with anonymized user ID"""
        user_id_hash = self.ai_service.hash_user_id_for_analytics(str(user_id))
        
        risk_analytics = RiskAnalytics(
            user_id_hash=user_id_hash,
            department=department or "unknown",
            risk_score=str(risk_data["risk_score"]),
            factors=risk_data.get("factors", {}),
            calculated_at=datetime.utcnow()
        )
        db.add(risk_analytics)
        await db.commit()
        await db.refresh(risk_analytics)
        return risk_analytics
    
    async def get_hr_dashboard(self, db: AsyncSession) -> Dict:
        """Get aggregated HR dashboard data"""
        # Total users
        total_users_result = await db.execute(select(func.count(User.id)).where(User.is_active == True))
        total_users = total_users_result.scalar() or 0
        
        # Active users today
        today_start = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
        active_today_result = await db.execute(
            select(func.count(func.distinct(Conversation.user_id))).where(
                Conversation.updated_at >= today_start
            )
        )
        active_users_today = active_today_result.scalar() or 0
        
        # Average mood score (last 7 days)
        week_ago = datetime.utcnow() - timedelta(days=7)
        mood_result = await db.execute(
            select(func.avg(func.cast(MoodTracking.mood_score, func.Float))).where(
                MoodTracking.created_at >= week_ago
            )
        )
        avg_mood = float(mood_result.scalar() or 0)
        
        # Risk analytics by department
        risk_result = await db.execute(
            select(
                RiskAnalytics.department,
                func.avg(func.cast(RiskAnalytics.risk_score, func.Float)).label("avg_risk"),
                func.count(RiskAnalytics.id).label("count")
            ).where(
                RiskAnalytics.calculated_at >= week_ago
            ).group_by(RiskAnalytics.department)
        )
        
        risk_analytics = []
        for row in risk_result.fetchall():
            risk_score = float(row.avg_risk or 0)
            risk_level = "low" if risk_score < 0.3 else ("medium" if risk_score < 0.6 else "high")
            risk_analytics.append({
                "department": row.department,
                "risk_score": risk_score,
                "risk_level": risk_level,
                "employee_count": row.count
            })
        
        # Top departments by activity
        activity_result = await db.execute(
            select(
                User.department,
                func.count(func.distinct(Conversation.user_id)).label("active_users")
            ).join(Conversation, User.id == Conversation.user_id).where(
                Conversation.updated_at >= week_ago
            ).group_by(User.department).order_by(func.count(func.distinct(Conversation.user_id)).desc()).limit(5)
        )
        
        top_departments = [
            {"department": row.department or "unknown", "active_users": row.active_users}
            for row in activity_result.fetchall()
        ]
        
        # Learning statistics
        learning_result = await db.execute(
            select(
                func.count(func.distinct(UserLearningProgress.user_id)).label("users_learning"),
                func.count(UserLearningProgress.id).label("total_progress")
            ).where(UserLearningProgress.created_at >= week_ago)
        )
        learning_row = learning_result.fetchone()
        
        learning_stats = {
            "users_learning": learning_row.users_learning or 0,
            "total_progress": learning_row.total_progress or 0
        }
        
        # Gamification stats
        quiz_result = await db.execute(
            select(func.count(QuizResult.id)).where(QuizResult.completed_at >= week_ago)
        )
        quizzes_completed = quiz_result.scalar() or 0
        
        gamification_stats = {
            "quizzes_completed": quizzes_completed,
            "active_learners": learning_row.users_learning or 0
        }
        
        return {
            "total_users": total_users,
            "active_users_today": active_users_today,
            "average_mood_score": avg_mood,
            "risk_analytics": risk_analytics,
            "top_departments_by_activity": top_departments,
            "learning_statistics": learning_stats,
            "gamification_stats": gamification_stats
        }

