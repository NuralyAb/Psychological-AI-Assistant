from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_default_user
from app.schemas.gamification import UserXPResponse, LevelInfo
from app.models.user import User
from app.services.gamification_service import GamificationService

router = APIRouter()


@router.get("/xp", response_model=UserXPResponse)
async def get_user_xp(
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Get user XP and level information"""
    gamification_service = GamificationService()
    user_xp = await gamification_service.get_or_create_user_xp(db, current_user.id)
    level_info = gamification_service.get_level_info(user_xp.total_xp)
    
    return UserXPResponse(
        total_xp=user_xp.total_xp,
        current_level=user_xp.current_level,
        streak_days=user_xp.streak_days,
        last_active_date=user_xp.last_active_date,
        xp_to_next_level=level_info.xp_to_next_level,
        level_progress_percent=level_info.progress_percent
    )
