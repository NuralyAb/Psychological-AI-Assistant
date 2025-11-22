from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.core.database import get_db
from app.core.dependencies import get_default_user, require_role
from app.models.analytics import RiskAnalytics
from app.schemas.analytics import HRDashboardResponse, RiskAnalyticsResponse
from app.schemas.user import UserRole
from app.models.user import User
from app.services.analytics_service import AnalyticsService

router = APIRouter()


@router.get("/hr/dashboard", response_model=HRDashboardResponse)
async def get_hr_dashboard(
    current_user: User = Depends(require_role(UserRole.HR)),
    db: AsyncSession = Depends(get_db)
):
    """Get HR dashboard with aggregated analytics"""
    analytics_service = AnalyticsService()
    dashboard_data = await analytics_service.get_hr_dashboard(db)
    
    return HRDashboardResponse(**dashboard_data)


@router.get("/hr/risk", response_model=List[RiskAnalyticsResponse])
async def get_risk_analytics(
    current_user: User = Depends(require_role(UserRole.HR)),
    db: AsyncSession = Depends(get_db),
    department: str = None
):
    """Get risk analytics by department"""
    from sqlalchemy import select, func
    from datetime import datetime, timedelta
    
    week_ago = datetime.utcnow() - timedelta(days=7)
    
    query = select(
        RiskAnalytics.department,
        func.avg(func.cast(RiskAnalytics.risk_score, func.Float)).label("avg_risk"),
        func.count(RiskAnalytics.id).label("count"),
        func.max(RiskAnalytics.calculated_at).label("calculated_at")
    ).where(
        RiskAnalytics.calculated_at >= week_ago
    ).group_by(RiskAnalytics.department)
    
    if department:
        query = query.where(RiskAnalytics.department == department)
    
    result = await db.execute(query)
    
    risk_list = []
    for row in result.fetchall():
        risk_score = float(row.avg_risk or 0)
        risk_level = "low" if risk_score < 0.3 else ("medium" if risk_score < 0.6 else "high")
        
        risk_list.append(RiskAnalyticsResponse(
            department=row.department,
            risk_score=risk_score,
            risk_level=risk_level,
            factors={},
            employee_count=row.count,
            calculated_at=row.calculated_at
        ))
    
    return risk_list


@router.post("/calculate-risk")
async def calculate_user_risk(
    current_user: User = Depends(get_default_user),
    db: AsyncSession = Depends(get_db)
):
    """Calculate and save risk score for current user"""
    analytics_service = AnalyticsService()
    
    risk_data = await analytics_service.calculate_risk_score(db, str(current_user.id))
    
    # Save with anonymized ID
    await analytics_service.save_risk_analytics(
        db,
        str(current_user.id),
        current_user.department,
        risk_data
    )
    
    return risk_data

