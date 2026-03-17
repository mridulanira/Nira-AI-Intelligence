"""API routes for analytics and retention risk analysis."""

from typing import List

from fastapi import APIRouter, HTTPException, status

from src.core.logger import get_logger
from src.services.analytics import AnalyticsService
from src.models import RetentionRiskAnalysis

logger = get_logger()
router = APIRouter(prefix="/api/v1/analytics", tags=["Analytics"])

analytics_service = AnalyticsService()


@router.post("/retention-risk/{member_id}", response_model=RetentionRiskAnalysis)
async def analyze_retention_risk(
    member_id: str,
    factors: dict,
) -> RetentionRiskAnalysis:
    """Analyze retention risk for a member.

    Args:
        member_id (str): Member identifier.
        factors (dict): Risk factors (0-100 scale).

    Returns:
        RetentionRiskAnalysis: Risk analysis result.

    Raises:
        HTTPException: If analysis fails.
    """
    try:
        analysis = analytics_service.analyze_member_retention_risk(member_id, factors)
        return analysis

    except Exception as e:
        logger.error(f"Retention risk analysis failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Retention risk analysis failed",
        )


@router.post("/retention-risk/bulk", response_model=List[RetentionRiskAnalysis])
async def bulk_analyze_retention_risk(
    member_data: List[dict],
) -> List[RetentionRiskAnalysis]:
    """Analyze retention risk for multiple members.

    Args:
        member_data (List[dict]): List of member data with factors.

    Returns:
        List[RetentionRiskAnalysis]: Risk analyses for all members.

    Raises:
        HTTPException: If analysis fails.
    """
    try:
        analyses = analytics_service.bulk_analyze_members(member_data)
        return analyses

    except Exception as e:
        logger.error(f"Bulk retention risk analysis failed: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Bulk analysis failed",
        )
