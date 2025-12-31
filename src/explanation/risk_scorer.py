"""Risk scoring algorithms."""

from typing import Dict, Any, List
from src.core.models import SecuritySignal, RiskLevel


class RiskScorer:
    """Calculates and normalizes risk scores."""
    
    def calculate_composite_score(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """
        Calculate composite risk score from multiple signals.
        
        Args:
            signals: List of security signals
        
        Returns:
            Dictionary with composite score and breakdown
        """
        if not signals:
            return {
                "composite_score": 0.0,
                "risk_level": RiskLevel.LOW.value,
                "breakdown": {},
            }
        
        # Weight by risk level
        weights = {
            RiskLevel.CRITICAL: 4.0,
            RiskLevel.HIGH: 3.0,
            RiskLevel.MEDIUM: 2.0,
            RiskLevel.LOW: 1.0,
        }
        
        weighted_sum = 0.0
        total_weight = 0.0
        
        breakdown = {
            "critical": 0,
            "high": 0,
            "medium": 0,
            "low": 0,
        }
        
        for signal in signals:
            weight = weights.get(signal.risk_level, 1.0)
            weighted_sum += signal.risk_score * weight
            total_weight += weight
            
            breakdown[signal.risk_level.value] += 1
        
        composite_score = weighted_sum / total_weight if total_weight > 0 else 0.0
        
        # Normalize to 0-100
        composite_score = min(100.0, composite_score)
        
        # Determine overall risk level
        risk_level = self._determine_risk_level(composite_score)
        
        return {
            "composite_score": round(composite_score, 2),
            "risk_level": risk_level.value,
            "breakdown": breakdown,
            "signal_count": len(signals),
        }
    
    def _determine_risk_level(self, score: float) -> RiskLevel:
        """Determine risk level from score."""
        if score >= 80:
            return RiskLevel.CRITICAL
        elif score >= 60:
            return RiskLevel.HIGH
        elif score >= 40:
            return RiskLevel.MEDIUM
        else:
            return RiskLevel.LOW
    
    def calculate_trend_score(
        self, historical_scores: List[float]
    ) -> Dict[str, Any]:
        """Calculate trend score from historical data."""
        if len(historical_scores) < 2:
            return {
                "trend": "insufficient_data",
                "trend_score": 0.0,
            }
        
        # Simple linear regression
        n = len(historical_scores)
        x_mean = (n - 1) / 2
        y_mean = sum(historical_scores) / n
        
        numerator = sum((i - x_mean) * (historical_scores[i] - y_mean) for i in range(n))
        denominator = sum((i - x_mean) ** 2 for i in range(n))
        
        if denominator == 0:
            slope = 0.0
        else:
            slope = numerator / denominator
        
        # Normalize slope to -1 to 1
        trend_score = max(-1.0, min(1.0, slope / 10.0))
        
        if trend_score > 0.1:
            trend = "worsening"
        elif trend_score < -0.1:
            trend = "improving"
        else:
            trend = "stable"
        
        return {
            "trend": trend,
            "trend_score": round(trend_score, 3),
            "slope": round(slope, 3),
        }
