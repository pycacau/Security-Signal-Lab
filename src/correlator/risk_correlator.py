"""Risk correlation engine."""

from typing import Dict, Any, List
from datetime import datetime
from src.core.models import RiskCorrelation
from src.core.models import SecuritySignal


class RiskCorrelator:
    """Correlates risks across time and multiple sources."""
    
    def correlate(
        self, historical_data: Dict[str, Any]
    ) -> RiskCorrelation:
        """
        Correlate risks from historical data.
        
        Args:
            historical_data: Dictionary containing:
                - commits: List of commit data
                - config_changes: List of configuration changes
                - code_signals: List of security signals
        
        Returns:
            RiskCorrelation object
        """
        signals: List[SecuritySignal] = historical_data.get("code_signals", [])
        config_changes = historical_data.get("config_changes", [])
        commits = historical_data.get("commits", [])
        
        # Calculate risk trajectory
        risk_trajectory = self._calculate_trajectory(signals, config_changes)
        
        # Identify contributing factors
        contributing_factors = self._identify_factors(signals, config_changes, commits)
        
        # Calculate correlation strength
        correlation_strength = self._calculate_correlation_strength(
            risk_trajectory, contributing_factors
        )
        
        # Generate timeline
        timeline = self._generate_timeline(signals, config_changes, commits)
        
        # Identify pattern
        pattern_name, pattern_id = self._identify_pattern(
            risk_trajectory, contributing_factors
        )
        
        # Generate explanation
        explanation = self._generate_explanation(
            pattern_name, risk_trajectory, contributing_factors
        )
        
        # Identify intervention points
        intervention_points = self._identify_intervention_points(
            risk_trajectory, timeline
        )
        
        return RiskCorrelation(
            pattern_id=pattern_id,
            pattern_name=pattern_name,
            risk_trajectory=risk_trajectory,
            contributing_factors=contributing_factors,
            correlation_strength=correlation_strength,
            timeline=timeline,
            explanation=explanation,
            intervention_points=intervention_points,
        )
    
    def _calculate_trajectory(
        self, signals: List[SecuritySignal], config_changes: List[Dict[str, Any]]
    ) -> List[float]:
        """Calculate risk trajectory over time."""
        # Combine signals and config changes
        all_events = []
        
        for signal in signals:
            all_events.append({
                "date": signal.detected_at,
                "risk": signal.risk_score,
            })
        
        for change in config_changes:
            all_events.append({
                "date": change.get("date", datetime.now()),
                "risk": change.get("risk_score", 0.0),
            })
        
        # Sort by date
        all_events.sort(key=lambda x: x["date"])
        
        # Calculate cumulative risk
        trajectory = []
        cumulative = 0.0
        
        for event in all_events:
            cumulative += event["risk"] * 0.1  # Decay factor
            trajectory.append(cumulative)
        
        return trajectory
    
    def _identify_factors(
        self,
        signals: List[SecuritySignal],
        config_changes: List[Dict[str, Any]],
        commits: List[Dict[str, Any]],
    ) -> List[str]:
        """Identify contributing factors to risk."""
        factors = []
        
        # Check signal patterns
        high_risk_signals = [s for s in signals if s.risk_score >= 70]
        if len(high_risk_signals) > 3:
            factors.append("Multiple high-risk code patterns detected")
        
        # Check config changes
        risky_config_changes = [
            c for c in config_changes if c.get("risk_level") in ["high", "critical"]
        ]
        if risky_config_changes:
            factors.append(f"{len(risky_config_changes)} risky configuration changes")
        
        # Check commit patterns
        if commits:
            rapid_commits = self._detect_rapid_changes(commits)
            if rapid_commits:
                factors.append("Rapid code changes without security review")
        
        return factors
    
    def _detect_rapid_changes(self, commits: List[Dict[str, Any]]) -> bool:
        """Detect if there are rapid commits indicating rushed changes."""
        if len(commits) < 5:
            return False
        
        # Check if many commits in short time
        commit_dates = [c.get("date", datetime.now()) for c in commits]
        commit_dates.sort()
        
        if len(commit_dates) >= 5:
            time_span = (commit_dates[-1] - commit_dates[0]).total_seconds() / 3600
            if time_span < 24 and len(commits) > 10:  # 10+ commits in <24h
                return True
        
        return False
    
    def _calculate_correlation_strength(
        self, trajectory: List[float], factors: List[str]
    ) -> float:
        """Calculate correlation strength (0-1)."""
        if not trajectory or not factors:
            return 0.0
        
        # Base strength on trajectory increase
        if len(trajectory) < 2:
            return 0.0
        
        increase = trajectory[-1] - trajectory[0]
        trajectory_factor = min(1.0, increase / 50.0)  # Normalize
        
        # Factor count contributes
        factor_factor = min(1.0, len(factors) / 3.0)
        
        return (trajectory_factor + factor_factor) / 2.0
    
    def _generate_timeline(
        self,
        signals: List[SecuritySignal],
        config_changes: List[Dict[str, Any]],
        commits: List[Dict[str, Any]],
    ) -> List[datetime]:
        """Generate chronological timeline of events."""
        timeline = []
        
        for signal in signals:
            timeline.append(signal.detected_at)
        
        for change in config_changes:
            timeline.append(change.get("date", datetime.now()))
        
        for commit in commits:
            timeline.append(commit.get("date", datetime.now()))
        
        return sorted(set(timeline))
    
    def _identify_pattern(
        self, trajectory: List[float], factors: List[str]
    ) -> tuple[str, str]:
        """Identify the risk pattern."""
        if not trajectory:
            return "No Pattern Detected", "none"
        
        if len(trajectory) >= 2:
            increase_rate = (trajectory[-1] - trajectory[0]) / len(trajectory)
            
            if increase_rate > 5.0:
                return "Accelerating Risk Trajectory", "accelerating"
            elif increase_rate > 0:
                return "Gradual Risk Accumulation", "gradual"
            elif increase_rate < -5.0:
                return "Risk Remediation", "improving"
        
        if "configuration" in " ".join(factors).lower():
            return "Configuration Drift Pattern", "config_drift"
        
        return "General Risk Pattern", "general"
    
    def _generate_explanation(
        self, pattern_name: str, trajectory: List[float], factors: List[str]
    ) -> str:
        """Generate educational explanation."""
        explanation = f"Pattern Analysis: {pattern_name}\n\n"
        
        if trajectory:
            explanation += (
                f"Risk trajectory shows a trend over {len(trajectory)} data points. "
                f"Initial risk: {trajectory[0]:.1f}, Current risk: {trajectory[-1]:.1f}.\n\n"
            )
        
        if factors:
            explanation += "Contributing factors identified:\n"
            for factor in factors:
                explanation += f"  - {factor}\n"
            explanation += "\n"
        
        explanation += (
            "This pattern suggests that multiple small decisions or changes have "
            "accumulated over time, creating a progressively riskier security posture. "
            "Understanding this trajectory helps identify where intervention would be "
            "most effective."
        )
        
        return explanation
    
    def _identify_intervention_points(
        self, trajectory: List[float], timeline: List[datetime]
    ) -> List[Dict[str, Any]]:
        """Identify optimal intervention points."""
        interventions = []
        
        if len(trajectory) < 3:
            return interventions
        
        # Find inflection points (where trajectory changes direction)
        for i in range(1, len(trajectory) - 1):
            prev_change = trajectory[i] - trajectory[i-1]
            next_change = trajectory[i+1] - trajectory[i]
            
            # Significant change point
            if abs(next_change - prev_change) > 5.0:
                interventions.append({
                    "point": i,
                    "date": timeline[i] if i < len(timeline) else datetime.now(),
                    "risk_level": trajectory[i],
                    "recommendation": "Critical intervention point - significant risk change detected",
                })
        
        return interventions
