"""Temporal pattern analysis."""

from typing import List, Dict, Any
from datetime import datetime, timedelta
from src.core.models import SecuritySignal


class TemporalAnalyzer:
    """Analyzes temporal patterns in security signals."""
    
    def analyze_temporal_patterns(
        self, signals: List[SecuritySignal], window_days: int = 30
    ) -> Dict[str, Any]:
        """
        Analyze temporal patterns in security signals.
        
        Args:
            signals: List of security signals over time
            window_days: Time window for analysis
        
        Returns:
            Dictionary with temporal analysis results
        """
        if not signals:
            return {
                "trend": "stable",
                "signal_count": 0,
                "risk_trajectory": [],
                "acceleration": 0.0,
            }
        
        # Sort signals by detection time
        sorted_signals = sorted(signals, key=lambda s: s.detected_at)
        
        # Calculate risk trajectory
        risk_trajectory = self._calculate_risk_trajectory(sorted_signals, window_days)
        
        # Determine trend
        trend = self._determine_trend(risk_trajectory)
        
        # Calculate acceleration
        acceleration = self._calculate_acceleration(risk_trajectory)
        
        return {
            "trend": trend,
            "signal_count": len(signals),
            "risk_trajectory": risk_trajectory,
            "acceleration": acceleration,
            "time_span_days": window_days,
            "analysis_date": datetime.now(),
        }
    
    def _calculate_risk_trajectory(
        self, signals: List[SecuritySignal], window_days: int
    ) -> List[Dict[str, Any]]:
        """Calculate risk trajectory over time."""
        trajectory = []
        start_date = signals[0].detected_at if signals else datetime.now()
        
        # Group signals by day
        daily_signals: Dict[datetime, List[SecuritySignal]] = {}
        for signal in signals:
            day = signal.detected_at.date()
            day_datetime = datetime.combine(day, datetime.min.time())
            if day_datetime not in daily_signals:
                daily_signals[day_datetime] = []
            daily_signals[day_datetime].append(signal)
        
        # Calculate daily risk scores
        current_date = start_date
        end_date = datetime.now()
        
        while current_date <= end_date:
            day_start = datetime.combine(current_date.date(), datetime.min.time())
            day_signals = daily_signals.get(day_start, [])
            
            if day_signals:
                avg_risk = sum(s.risk_score for s in day_signals) / len(day_signals)
                max_risk = max(s.risk_score for s in day_signals)
            else:
                avg_risk = 0.0
                max_risk = 0.0
            
            trajectory.append({
                "date": day_start.isoformat(),
                "avg_risk": avg_risk,
                "max_risk": max_risk,
                "signal_count": len(day_signals),
            })
            
            current_date += timedelta(days=1)
            if (current_date - start_date).days > window_days:
                break
        
        return trajectory
    
    def _determine_trend(self, trajectory: List[Dict[str, Any]]) -> str:
        """Determine overall trend from trajectory."""
        if len(trajectory) < 2:
            return "insufficient_data"
        
        # Compare first and last thirds
        third = len(trajectory) // 3
        early_avg = sum(t["avg_risk"] for t in trajectory[:third]) / third
        late_avg = sum(t["avg_risk"] for t in trajectory[-third:]) / third
        
        if late_avg > early_avg * 1.2:
            return "worsening"
        elif late_avg < early_avg * 0.8:
            return "improving"
        else:
            return "stable"
    
    def _calculate_acceleration(self, trajectory: List[Dict[str, Any]]) -> float:
        """Calculate acceleration of risk increase (positive = accelerating)."""
        if len(trajectory) < 3:
            return 0.0
        
        # Simple linear regression on risk scores
        risks = [t["avg_risk"] for t in trajectory]
        n = len(risks)
        
        # Calculate second derivative (acceleration)
        if n < 3:
            return 0.0
        
        # Average change in velocity
        velocities = []
        for i in range(1, n):
            velocities.append(risks[i] - risks[i-1])
        
        if len(velocities) < 2:
            return 0.0
        
        acceleration = sum(velocities[i] - velocities[i-1] for i in range(1, len(velocities)))
        return acceleration / (len(velocities) - 1) if len(velocities) > 1 else 0.0
