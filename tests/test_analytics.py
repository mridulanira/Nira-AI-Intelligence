"""Tests for analytics service."""

from src.services.analytics import AnalyticsService


def test_analytics_service_initialization():
    """Test analytics service initialization."""
    service = AnalyticsService()
    assert service is not None


def test_calculate_risk_score():
    """Test risk score calculation."""
    service = AnalyticsService()

    factors = {
        "inactivity": 50,
        "engagement_decline": 40,
        "complaint_history": 30,
        "payment_issues": 20,
        "support_tickets": 10,
    }

    score = service.calculate_risk_score(factors)

    assert 0 <= score <= 100
    # Expected: 50*0.30 + 40*0.25 + 30*0.20 + 20*0.15 + 10*0.10 = 37.0
    assert score == 37.0


def test_determine_risk_level():
    """Test risk level determination."""
    service = AnalyticsService()

    assert service.determine_risk_level(20) == "LOW"
    assert service.determine_risk_level(50) == "MEDIUM"
    assert service.determine_risk_level(80) == "HIGH"


def test_analyze_member_retention_risk():
    """Test member retention risk analysis."""
    service = AnalyticsService()

    factors = {
        "inactivity": 70,
        "engagement_decline": 60,
        "complaint_history": 40,
        "payment_issues": 30,
        "support_tickets": 20,
    }

    analysis = service.analyze_member_retention_risk("member_123", factors)

    assert analysis.member_id == "member_123"
    assert analysis.risk_level in ["LOW", "MEDIUM", "HIGH"]
    assert 0 <= analysis.risk_score <= 100
    assert len(analysis.recommendations) > 0
