from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc, delete
from typing import List

from app.core.database import get_db
from app.core.dependencies import get_default_user
from app.schemas.conversation import MessageCreate, MessageResponse, ChatResponse, ConversationResponse
from app.models.conversation import Conversation, Message
from app.models.user import User
from app.services.ai_service import AIService
from app.services.gamification_service import GamificationService

router = APIRouter()


@router.get("/messages", response_model=List[MessageResponse])
async def get_messages(
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db),
    limit: int = 50
):
    """Get recent messages"""
    result = await db.execute(
        select(Conversation).where(Conversation.user_id == current_user.id).limit(1)
    )
    conversation = result.scalar_one_or_none()
    
    if not conversation:
        return []
    
    msg_result = await db.execute(
        select(Message)
        .where(Message.conversation_id == conversation.id)
        .order_by(desc(Message.created_at))
        .limit(limit)
    )
    messages = list(reversed(msg_result.scalars().all()))
    return [MessageResponse.model_validate(msg) for msg in messages]


@router.post("/message", response_model=ChatResponse)
async def send_message(
    message_data: MessageCreate,
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Send message to AI and get response"""
    ai_service = AIService()
    gamification_service = GamificationService()
    
    result = await db.execute(
        select(Conversation).where(Conversation.user_id == current_user.id).limit(1)
    )
    conversation = result.scalar_one_or_none()
    
    if not conversation:
        conversation = Conversation(
            user_id=current_user.id,
            title="Чат с Bereke Mentor",
            context_type=None
        )
        db.add(conversation)
        await db.commit()
        await db.refresh(conversation)
    
    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=message_data.content
    )
    db.add(user_message)
    await db.commit()
    await db.refresh(user_message)
    
    history_result = await db.execute(
        select(Message)
        .where(Message.conversation_id == conversation.id)
        .order_by(desc(Message.created_at))
        .limit(10)
    )
    recent_messages = list(reversed(history_result.scalars().all()))
    history = [MessageResponse.model_validate(msg) for msg in recent_messages[:-1]]
    
    user_xp = await gamification_service.get_or_create_user_xp(db, current_user.id)
    
    ai_response, mood_score, intent, xp_to_award = await ai_service.process_message(
        user_message=message_data.content,
        conversation_history=history,
        user_context={"department": current_user.department or "Общий", "level": user_xp.current_level},
        context_type=None
    )
    
    ai_message = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=ai_response,
        mood_score=str(mood_score) if mood_score else None,
        intent=intent,
        xp_awarded=str(xp_to_award)
    )
    db.add(ai_message)
    
    user_xp, level_up = await gamification_service.award_xp(db, current_user.id, xp_to_award, "message")
    
    await db.commit()
    await db.refresh(ai_message)
    await db.refresh(user_message)
    await db.refresh(conversation)
    
    conv_response = ConversationResponse(
        id=conversation.id,
        user_id=conversation.user_id,
        title=conversation.title,
        context_type=conversation.context_type,
        created_at=conversation.created_at,
        updated_at=conversation.updated_at,
        messages=[]
    )
    
    return ChatResponse(
        message=MessageResponse.model_validate(ai_message),
        user_message=MessageResponse.model_validate(user_message),
        conversation=conv_response,
        user_xp=user_xp.total_xp,
        level_up=level_up
    )


@router.delete("/messages", status_code=status.HTTP_204_NO_CONTENT)
async def clear_chat(
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Clear all messages from user's conversation"""
    result = await db.execute(
        select(Conversation).where(Conversation.user_id == current_user.id).limit(1)
    )
    conversation = result.scalar_one_or_none()
    
    if not conversation:
        return
    
    await db.execute(
        delete(Message).where(Message.conversation_id == conversation.id)
    )
    
    await db.commit()
    return None
