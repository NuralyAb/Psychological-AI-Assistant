from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
import uuid

from app.core.database import get_db
from app.core.dependencies import get_default_user
from app.models.learning import LearningContent, UserLearningProgress
from app.models.user import User
from app.services.gamification_service import GamificationService

router = APIRouter()


@router.get("/content", response_model=List[dict])
async def get_learning_content(
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db),
    topic: str = None
):
    """Get available learning content"""
    query = select(LearningContent).where(LearningContent.is_active == True)
    if topic:
        query = query.where(LearningContent.topic == topic)
    
    result = await db.execute(query)
    content_list = result.scalars().all()
    
    return [
        {
            "id": str(c.id),
            "title": c.title,
            "content": c.content,
            "content_type": c.content_type,
            "topic": c.topic,
            "difficulty": c.difficulty,
            "xp_reward": c.xp_reward
        }
        for c in content_list
    ]


@router.get("/content/{content_id}")
async def get_learning_content_item(
    content_id: uuid.UUID,
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Get specific learning content"""
    result = await db.execute(select(LearningContent).where(LearningContent.id == content_id))
    content = result.scalar_one_or_none()
    
    if not content:
        raise HTTPException(status_code=404, detail="Content not found")
    
    # Check user progress
    progress_result = await db.execute(
        select(UserLearningProgress).where(
            UserLearningProgress.user_id == current_user.id,
            UserLearningProgress.content_id == content_id
        )
    )
    progress = progress_result.scalar_one_or_none()
    
    return {
        "id": str(content.id),
        "title": content.title,
        "content": content.content,
        "content_type": content.content_type,
        "topic": content.topic,
        "difficulty": content.difficulty,
        "xp_reward": content.xp_reward,
        "progress_percent": progress.progress_percent if progress else 0,
        "completed": progress.completed_at is not None if progress else False
    }


@router.post("/content/{content_id}/complete")
async def complete_learning_content(
    content_id: uuid.UUID,
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Mark learning content as completed"""
    result = await db.execute(select(LearningContent).where(LearningContent.id == content_id))
    content = result.scalar_one_or_none()
    
    if not content:
        raise HTTPException(status_code=404, detail="Content not found")
    
    # Get or create progress
    progress_result = await db.execute(
        select(UserLearningProgress).where(
            UserLearningProgress.user_id == current_user.id,
            UserLearningProgress.content_id == content_id
        )
    )
    progress = progress_result.scalar_one_or_none()
    
    from datetime import datetime
    
    if not progress:
        progress = UserLearningProgress(
            user_id=current_user.id,
            content_id=content_id,
            progress_percent=100,
            completed_at=datetime.utcnow()
        )
        db.add(progress)
    else:
        progress.progress_percent = 100
        if not progress.completed_at:
            progress.completed_at = datetime.utcnow()
    
    # Award XP
    gamification_service = GamificationService()
    user_xp, level_up = await gamification_service.award_xp(
        db,
        current_user.id,
        content.xp_reward,
        "learning"
    )
    
    # Check badges
    from sqlalchemy import func
    learning_count_result = await db.execute(
        select(func.count(UserLearningProgress.id)).where(
            UserLearningProgress.user_id == current_user.id,
            UserLearningProgress.completed_at.isnot(None)
        )
    )
    learning_count = learning_count_result.scalar() or 0
    
    await gamification_service.check_and_award_badges(
        db,
        current_user.id,
        user_xp,
        learning_count=learning_count
    )
    
    await db.commit()
    await db.refresh(progress)
    
    return {
        "completed": True,
        "xp_earned": content.xp_reward,
        "level_up": level_up
    }


@router.get("/progress")
async def get_learning_progress(
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Get user's learning progress"""
    result = await db.execute(
        select(UserLearningProgress, LearningContent)
        .join(LearningContent, UserLearningProgress.content_id == LearningContent.id)
        .where(UserLearningProgress.user_id == current_user.id)
    )
    
    progress_list = []
    for progress, content in result.fetchall():
        progress_list.append({
            "content_id": str(content.id),
            "content_title": content.title,
            "progress_percent": progress.progress_percent,
            "completed": progress.completed_at is not None,
            "completed_at": progress.completed_at
        })
    
    return progress_list

