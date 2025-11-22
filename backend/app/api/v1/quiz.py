from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
import uuid
from datetime import datetime

from app.core.database import get_db
from app.core.dependencies import get_default_user
from app.schemas.quiz import QuizResponse, QuizQuestionResponse, QuizSubmit, QuizResultResponse
from app.models.quiz import Quiz, QuizQuestion, QuizResult
from app.models.user import User
from app.services.gamification_service import GamificationService

router = APIRouter()


@router.get("", response_model=List[QuizResponse])
async def get_quizzes(
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db),
    topic: str = None
):
    """Get available quizzes"""
    query = select(Quiz).where(Quiz.is_active == True)
    if topic:
        query = query.where(Quiz.topic == topic)
    
    result = await db.execute(query)
    quizzes = result.scalars().all()
    
    quiz_list = []
    for quiz in quizzes:
        # Load questions
        q_result = await db.execute(
            select(QuizQuestion)
            .where(QuizQuestion.quiz_id == quiz.id)
            .order_by(QuizQuestion.order)
        )
        # Parse options from JSONB
        questions = []
        for q in q_result.scalars().all():
            options_list = q.options if isinstance(q.options, list) else (q.options if q.options else [])
            questions.append(QuizQuestionResponse(
                id=q.id,
                question_text=q.question_text,
                options=options_list,
                order=q.order
            ))
        
        quiz_data = QuizResponse.model_validate(quiz)
        quiz_data.questions = questions
        quiz_list.append(quiz_data)
    
    return quiz_list


@router.get("/{quiz_id}", response_model=QuizResponse)
async def get_quiz(
    quiz_id: uuid.UUID,
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Get specific quiz with questions"""
    result = await db.execute(select(Quiz).where(Quiz.id == quiz_id))
    quiz = result.scalar_one_or_none()
    
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    
    # Load questions
    q_result = await db.execute(
        select(QuizQuestion)
        .where(QuizQuestion.quiz_id == quiz_id)
        .order_by(QuizQuestion.order)
    )
    # Parse options from JSONB
    questions_list = []
    for q in q_result.scalars().all():
        options_list = q.options if isinstance(q.options, list) else (q.options if q.options else [])
        questions_list.append(QuizQuestionResponse(
            id=q.id,
            question_text=q.question_text,
            options=options_list,
            order=q.order
        ))
    questions = questions_list
    
    quiz_data = QuizResponse.model_validate(quiz)
    quiz_data.questions = questions
    return quiz_data


@router.post("/{quiz_id}/submit", response_model=QuizResultResponse)
async def submit_quiz(
    quiz_id: uuid.UUID,
    answers: QuizSubmit,
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Submit quiz answers and get results"""
    if answers.quiz_id != quiz_id:
        raise HTTPException(status_code=400, detail="Quiz ID mismatch")
    
    # Get quiz and questions
    quiz_result = await db.execute(select(Quiz).where(Quiz.id == quiz_id))
    quiz = quiz_result.scalar_one_or_none()
    
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")
    
    q_result = await db.execute(
        select(QuizQuestion).where(QuizQuestion.quiz_id == quiz_id).order_by(QuizQuestion.order)
    )
    questions = list(q_result.scalars().all())
    
    if not questions:
        raise HTTPException(status_code=400, detail="Quiz has no questions")
    
    # Calculate score
    total_questions = len(questions)
    correct_answers = 0
    
    for question in questions:
        user_answer = answers.answers.get(str(question.id))
        if user_answer is not None and user_answer == question.correct_answer:
            correct_answers += 1
    
    score = (correct_answers / total_questions) * 100 if total_questions > 0 else 0
    
    # Save result
    quiz_result = QuizResult(
        user_id=current_user.id,
        quiz_id=quiz_id,
        score=score,
        total_questions=total_questions,
        correct_answers=correct_answers,
        completed_at=datetime.utcnow()
    )
    db.add(quiz_result)
    
    # Award XP
    gamification_service = GamificationService()
    xp_to_award = gamification_service.XP_QUIZ_COMPLETE
    if score == 100:
        xp_to_award += gamification_service.XP_QUIZ_PERFECT
    
    user_xp, level_up = await gamification_service.award_xp(db, current_user.id, xp_to_award, "quiz")
    
    # Check badges
    from sqlalchemy import func
    quiz_count_result = await db.execute(
        select(func.count(QuizResult.id)).where(QuizResult.user_id == current_user.id)
    )
    quiz_count = quiz_count_result.scalar() or 0
    
    await gamification_service.check_and_award_badges(
        db,
        current_user.id,
        user_xp,
        quiz_count=quiz_count
    )
    
    await db.commit()
    await db.refresh(quiz_result)
    
    return QuizResultResponse(
        id=quiz_result.id,
        quiz_id=quiz_result.quiz_id,
        score=quiz_result.score,
        total_questions=quiz_result.total_questions,
        correct_answers=quiz_result.correct_answers,
        time_spent_seconds=quiz_result.time_spent_seconds,
        completed_at=quiz_result.completed_at,
        xp_earned=xp_to_award,
        level_up=level_up
    )


@router.get("/results/history", response_model=List[QuizResultResponse])
async def get_quiz_history(
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db),
    limit: int = 20
):
    """Get user's quiz results history"""
    result = await db.execute(
        select(QuizResult)
        .where(QuizResult.user_id == current_user.id)
        .order_by(QuizResult.completed_at.desc())
        .limit(limit)
    )
    results = result.scalars().all()
    return [QuizResultResponse.model_validate(r) for r in results]

