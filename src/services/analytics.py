"""Analytics and retention risk analysis service."""

from datetime import datetime
from typing import List, Dict

from src.core.logger import get_logger
from src.models import RetentionRiskAnalysis

logger = get_logger()


class AnalyticsService:
    """Service for member analytics and retention risk analysis."""

    # Risk factors and their weights
    RISK_FACTORS = {
        "inactivity": 0.30,
        "engagement_decline": 0.25,
        "complaint_history": 0.20,
        "payment_issues": 0.15,
        "support_tickets": 0.10,
    }

    def __init__(self):
        """Initialize analytics service."""
        logger.info("Analytics Service initialized")

    def calculate_risk_score(self, factors: Dict[str, float]) -> float:
        """Calculate member risk score from multiple factors.

        Args:
            factors (Dict[str, float]): Risk factors and their values (0-100).

        Returns:
            float: Aggregated risk score (0-100).
        """
        risk_score = 0.0

        for factor_name, weight in self.RISK_FACTORS.items():
            if factor_name in factors:
                risk_score += factors[factor_name] * weight

        return min(100.0, risk_score)

    def determine_risk_level(self, risk_score: float) -> str:
        """Determine risk level from score.

        Args:
            risk_score (float): Risk score (0-100).

        Returns:
            str: Risk level (LOW, MEDIUM, HIGH).
        """
        if risk_score < 33:
            return "LOW"
        elif risk_score < 66:
            return "MEDIUM"
        else:
            return "HIGH"

    def generate_recommendations(
        self, risk_level: str, factors: Dict[str, float]
    ) -> List[str]:
        """Generate retention recommendations based on risk profile.

        Args:
            risk_level (str): Risk level classification.
            factors (Dict[str, float]): Risk factors.

        Returns:
            List[str]: List of recommendations.
        """
        recommendations = []

        # Base recommendations by risk level
        if risk_level == "HIGH":
            recommendations.append("Schedule immediate member check-in call")
            recommendations.append("Offer special renewal incentive or loyalty reward")
            recommendations.append("Assign dedicated account manager")
            recommendations.append("Provide personalized value summary")

        elif risk_level == "MEDIUM":
            recommendations.append("Send personalized engagement email")
            recommendations.append("Highlight member benefits and value")
            recommendations.append("Offer relevant training or resources")
            recommendations.append("Request member feedback survey")

        else:  # LOW
            recommendations.append("Maintain regular communication")
            recommendations.append("Continue standard member engagement")
            recommendations.append("Monitor for changes in engagement patterns")

        # Specific recommendations based on top factors
        if factors.get("inactivity", 0) > 50:
            recommendations.append("Create customized engagement plan")

        if factors.get("payment_issues", 0) > 50:
            recommendations.append("Review payment options and flexibility")

        if factors.get("complaint_history", 0) > 50:
            recommendations.append("Address unresolved complaints prioritized")

        return recommendations

    def analyze_member_retention_risk(
        self, member_id: str, factors: Dict[str, float]
    ) -> RetentionRiskAnalysis:
        """Analyze retention risk for a member.

        Args:
            member_id (str): Member identifier.
            factors (Dict[str, float]): Risk factors (0-100 scale).

        Returns:
            RetentionRiskAnalysis: Complete analysis result.
        """
        try:
            # Calculate risk score
            risk_score = self.calculate_risk_score(factors)

            # Determine risk level
            risk_level = self.determine_risk_level(risk_score)

            # Identify contributing factors
            contributing_factors = [
                f"{factor}: {int(value)}%"
                for factor, value in sorted(
                    factors.items(), key=lambda x: x[1], reverse=True
                )
                if value > 0
            ]

            # Generate recommendations
            recommendations = self.generate_recommendations(risk_level, factors)

            # Create analysis
            analysis = RetentionRiskAnalysis(
                member_id=member_id,
                risk_level=risk_level,
                risk_score=risk_score,
                contributing_factors=contributing_factors,
                recommendations=recommendations,
                analysis_timestamp=datetime.utcnow(),
            )

            logger.info(
                f"Retention risk analysis completed for member {member_id}: "
                f"Risk Level={risk_level}, Score={risk_score:.1f}"
            )

            return analysis

        except Exception as e:
            logger.error(f"Failed to analyze retention risk: {str(e)}")
            raise

    def bulk_analyze_members(
        self, member_data: List[Dict[str, any]]
    ) -> List[RetentionRiskAnalysis]:
        """Analyze retention risk for multiple members.

        Args:
            member_data (List[Dict[str, any]]): List of member data with factors.

        Returns:
            List[RetentionRiskAnalysis]: Analyses for all members.
        """
        analyses = []

        for member_info in member_data:
            member_id = member_info.get("member_id")
            factors = member_info.get("factors", {})

            try:
                analysis = self.analyze_member_retention_risk(member_id, factors)
                analyses.append(analysis)
            except Exception as e:
                logger.warning(
                    f"Failed to analyze member {member_id}: {str(e)}"
                )

        logger.info(
            f"Bulk analysis completed for {len(analyses)} members"
        )
        return analyses
