import math
from typing import Tuple
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.gamification import UserXP
from app.schemas.gamification import LevelInfo
import uuid
from datetime import date


class GamificationService:
    """Simplified gamification service: XP and levels only"""
    
    XP_MESSAGE = 5
    XP_LONG_MESSAGE = 2
    
    def calculate_level(self, total_xp: int) -> int:
        """Calculate level from total XP"""
        level = int(math.sqrt(total_xp / 100)) + 1
        return min(level, 50)
    
    def get_level_info(self, total_xp: int) -> LevelInfo:
        """Get detailed level information"""
        current_level = self.calculate_level(total_xp)
        
        xp_for_current_level = ((current_level - 1) ** 2) * 100
        xp_for_next_level = (current_level ** 2) * 100
        
        xp_to_next_level = xp_for_next_level - total_xp
        xp_in_current_level = total_xp - xp_for_current_level
        xp_needed_for_level = xp_for_next_level - xp_for_current_level
        
        progress_percent = (xp_in_current_level / xp_needed_for_level * 100) if xp_needed_for_level > 0 else 100
        
        return LevelInfo(
            current_level=current_level,
            total_xp=total_xp,
            xp_for_current_level=xp_for_current_level,
            xp_for_next_level=xp_for_next_level,
            xp_to_next_level=xp_to_next_level,
            progress_percent=min(100, max(0, progress_percent))
        )
    
    async def get_or_create_user_xp(self, db: AsyncSession, user_id) -> UserXP:
        """Get or create UserXP record"""
        result = await db.execute(select(UserXP).where(UserXP.user_id == user_id))
        user_xp = result.scalar_one_or_none()
        
        if not user_xp:
            user_xp = UserXP(
                user_id=user_id,
                total_xp=0,
                current_level=1,
                streak_days=0,
                last_active_date=None
            )
            db.add(user_xp)
            await db.commit()
            await db.refresh(user_xp)
        
        return user_xp
    
    async def award_xp(
        self,
        db: AsyncSession,
        user_id,
        xp_amount: int,
        reason: str = "message"
    ) -> Tuple[UserXP, bool]:
        """
        Award XP to user
        Returns: (user_xp, level_up_occurred)
        """
        user_xp = await self.get_or_create_user_xp(db, user_id)
        
        old_level = user_xp.current_level
        user_xp.total_xp += xp_amount
        
        new_level = self.calculate_level(user_xp.total_xp)
        user_xp.current_level = new_level
        
        today = date.today()
        if user_xp.last_active_date:
            days_diff = (today - user_xp.last_active_date).days
            if days_diff == 1:
                user_xp.streak_days += 1
            elif days_diff > 1:
                user_xp.streak_days = 1
        else:
            user_xp.streak_days = 1
        
        user_xp.last_active_date = today
        
        await db.commit()
        await db.refresh(user_xp)
        
        level_up = new_level > old_level
        return user_xp, level_up
