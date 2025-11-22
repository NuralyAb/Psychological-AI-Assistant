from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional
import uuid

from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserRole


async def get_default_user(db: AsyncSession = Depends(get_db)) -> User:
    """Get or create default user (no authentication required)."""
    result = await db.execute(select(User).where(User.email == "default@bereke.kz"))
    user = result.scalar_one_or_none()
    
    if not user:
        from app.core.database import ID_DEFAULT
        user = User(
            id=ID_DEFAULT(),
            email="default@bereke.kz",
            password_hash="",
            full_name="Default User",
            department="Общий",
            position="Сотрудник",
            role="employee",
            is_active=True
        )
        db.add(user)
        await db.commit()
        await db.refresh(user)
        
        from app.services.gamification_service import GamificationService
        gamification_service = GamificationService()
        await gamification_service.get_or_create_user_xp(db, user.id)
    
    return user


get_current_user = get_default_user
get_current_active_user = get_default_user


def require_role(required_role: UserRole):
    """Dependency to require specific role (always allows for default user)."""
    async def role_checker(current_user: User = Depends(get_default_user)) -> User:
        return current_user
    return role_checker

