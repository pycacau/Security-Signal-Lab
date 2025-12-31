"""Risk path tracking - tracks how systems move toward risk."""

from typing import List, Dict, Any
from datetime import datetime
from src.core.models import SecuritySignal


class RiskPathTracker:
    """Tracks the path a system takes toward increased risk."""
    
    def track_path(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """
        Track the risk path from historical signals.
        
        Args:
            signals: List of security signals over time
        
        Returns:
            Dictionary with path analysis
        """
        if not signals:
            return {
                "path_exists": False,
                "steps": [],
                "current_state": "stable",
            }
        
        # Sort by time
        sorted_signals = sorted(signals, key=lambda s: s.detected_at)
        
        # Identify path steps
        steps = self._identify_steps(sorted_signals)
        
        # Determine current state
        current_state = self._determine_state(sorted_signals)
        
        # Calculate path metrics
        path_metrics = self._calculate_metrics(sorted_signals)
        
        return {
            "path_exists": len(steps) > 0,
            "steps": steps,
            "current_state": current_state,
            "metrics": path_metrics,
            "visualization_data": self._prepare_visualization(sorted_signals),
        }
    
    def _identify_steps(self, signals: List[SecuritySignal]) -> List[Dict[str, Any]]:
        """Identify key steps in the risk path."""
        steps = []
        
        # Group signals by type to identify patterns
        signal_groups: Dict[str, List[SecuritySignal]] = {}
        for signal in signals:
            signal_type = signal.signal_type.value
            if signal_type not in signal_groups:
                signal_groups[signal_type] = []
            signal_groups[signal_type].append(signal)
        
        # Create steps from grouped signals
        step_id = 1
        for signal_type, type_signals in signal_groups.items():
            if len(type_signals) >= 2:  # Recurring pattern
                avg_risk = sum(s.risk_score for s in type_signals) / len(type_signals)
                steps.append({
                    "step_id": step_id,
                    "signal_type": signal_type,
                    "description": f"{len(type_signals)} {signal_type} signals detected",
                    "average_risk": avg_risk,
                    "first_seen": type_signals[0].detected_at.isoformat(),
                    "last_seen": type_signals[-1].detected_at.isoformat(),
                })
                step_id += 1
        
        return steps
    
    def _determine_state(self, signals: List[SecuritySignal]) -> str:
        """Determine current risk state."""
        if not signals:
            return "stable"
        
        recent_signals = [s for s in signals if (datetime.now() - s.detected_at).days <= 7]
        
        if not recent_signals:
            return "stable"
        
        avg_recent_risk = sum(s.risk_score for s in recent_signals) / len(recent_signals)
        
        if avg_recent_risk >= 80:
            return "critical"
        elif avg_recent_risk >= 60:
            return "high_risk"
        elif avg_recent_risk >= 40:
            return "moderate_risk"
        else:
            return "low_risk"
    
    def _calculate_metrics(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """Calculate path metrics."""
        if not signals:
            return {}
        
        risks = [s.risk_score for s in signals]
        
        return {
            "total_signals": len(signals),
            "average_risk": sum(risks) / len(risks),
            "max_risk": max(risks),
            "risk_velocity": (risks[-1] - risks[0]) / len(risks) if len(risks) > 1 else 0.0,
            "time_span_days": (signals[-1].detected_at - signals[0].detected_at).days,
        }
    
    def _prepare_visualization(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """Prepare data for visualization."""
        return {
            "timeline": [s.detected_at.isoformat() for s in signals],
            "risk_scores": [s.risk_score for s in signals],
            "risk_levels": [s.risk_level.value for s in signals],
            "signal_types": [s.signal_type.value for s in signals],
        }
