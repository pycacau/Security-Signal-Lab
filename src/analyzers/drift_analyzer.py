"""Configuration drift analysis."""

from typing import Dict, Any, List
from datetime import datetime, timedelta
from src.core.models import DriftAnalysis


class ConfigDriftAnalyzer:
    """Analyzes configuration drift over time."""
    
    def analyze_drift(
        self,
        baseline: Dict[str, Any],
        current: Dict[str, Any],
        baseline_date: datetime | None = None,
        current_date: datetime | None = None,
    ) -> DriftAnalysis:
        """
        Analyze drift between baseline and current configurations.
        
        Args:
            baseline: Baseline configuration snapshot
            current: Current configuration snapshot
            baseline_date: Date of baseline (defaults to 30 days ago)
            current_date: Date of current config (defaults to now)
        
        Returns:
            DriftAnalysis object with degradation metrics
        """
        if baseline_date is None:
            baseline_date = datetime.now() - timedelta(days=30)
        if current_date is None:
            current_date = datetime.now()
        
        time_span = (current_date - baseline_date).days
        
        # Calculate degradation score
        degradation_score = self._calculate_degradation(baseline, current)
        
        # Identify risk changes
        risk_changes = self._identify_risk_changes(baseline, current)
        
        # Generate explanation
        explanation = self._generate_explanation(degradation_score, risk_changes, time_span)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(risk_changes)
        
        return DriftAnalysis(
            baseline_snapshot=baseline,
            current_snapshot=current,
            degradation_score=degradation_score,
            risk_changes=risk_changes,
            time_span_days=time_span,
            analyzed_at=datetime.now(),
            explanation=explanation,
            recommendations=recommendations,
        )
    
    def _calculate_degradation(
        self, baseline: Dict[str, Any], current: Dict[str, Any]
    ) -> float:
        """Calculate overall degradation score (0-100)."""
        score = 0.0
        total_weight = 0.0
        
        # Check for security-critical settings degradation
        security_settings = [
            ("auth", "require_mfa"),
            ("auth", "session_timeout"),
            ("ssl", "verify"),
            ("cors", "allowed_origins"),
            ("debug", "enabled"),
        ]
        
        for path, key in security_settings:
            baseline_value = self._nested_get(baseline, f"{path}.{key}")
            current_value = self._nested_get(current, f"{path}.{key}")
            
            if baseline_value is not None and current_value is not None:
                weight = 20.0  # Each security setting is important
                degradation = self._compare_security_setting(
                    key, baseline_value, current_value
                )
                score += degradation * weight
                total_weight += weight
        
        if total_weight == 0:
            return 0.0
        
        return min(100.0, score / total_weight * 5)  # Normalize to 0-100
    
    def _compare_security_setting(
        self, setting_name: str, baseline: Any, current: Any
    ) -> float:
        """Compare security settings and return degradation (0-1)."""
        # For boolean settings, False -> True is degradation
        if isinstance(baseline, bool) and isinstance(current, bool):
            if baseline and not current:
                return 1.0  # Security was enabled, now disabled
            elif not baseline and current:
                return 0.0  # Security was disabled, now enabled
            else:
                return 0.0
        
        # For timeouts, longer is riskier
        if "timeout" in setting_name.lower():
            if isinstance(baseline, (int, float)) and isinstance(current, (int, float)):
                if current > baseline:
                    return min(1.0, (current - baseline) / baseline)
                return 0.0
        
        # For lists (like CORS origins), check if became more permissive
        if isinstance(baseline, list) and isinstance(current, list):
            if "*" in current and "*" not in baseline:
                return 1.0
        
        return 0.0
    
    def _identify_risk_changes(
        self, baseline: Dict[str, Any], current: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Identify specific risk changes."""
        changes = []
        
        # Check each path for changes
        def traverse(base: Dict[str, Any], curr: Dict[str, Any], path: str = ""):
            for key in set(list(base.keys()) + list(curr.keys())):
                current_path = f"{path}.{key}" if path else key
                
                base_value = base.get(key)
                curr_value = curr.get(key)
                
                if base_value != curr_value:
                    if self._is_security_relevant(key, base_value, curr_value):
                        changes.append({
                            "path": current_path,
                            "baseline": str(base_value),
                            "current": str(curr_value),
                            "risk_level": self._assess_change_risk(key, base_value, curr_value),
                        })
                
                if isinstance(base_value, dict) and isinstance(curr_value, dict):
                    traverse(base_value, curr_value, current_path)
        
        traverse(baseline, current)
        return changes
    
    def _is_security_relevant(self, key: str, old_value: Any, new_value: Any) -> bool:
        """Check if a change is security-relevant."""
        security_keys = [
            "auth", "password", "secret", "key", "token", "ssl", "tls",
            "cors", "debug", "verify", "encryption", "session",
        ]
        key_lower = key.lower()
        return any(sec_key in key_lower for sec_key in security_keys)
    
    def _assess_change_risk(self, key: str, old_value: Any, new_value: Any) -> str:
        """Assess risk level of a change."""
        key_lower = key.lower()
        
        # Disabling security features
        if "verify" in key_lower or "auth" in key_lower:
            if old_value is True and new_value is False:
                return "high"
        
        # Increasing timeouts
        if "timeout" in key_lower or "duration" in key_lower:
            if isinstance(old_value, (int, float)) and isinstance(new_value, (int, float)):
                if new_value > old_value * 2:
                    return "medium"
        
        return "low"
    
    def _nested_get(self, config: Dict[str, Any], path: str) -> Any:
        """Get nested configuration value."""
        keys = path.split(".")
        current = config
        
        for key in keys:
            if isinstance(current, dict):
                current = current.get(key)
                if current is None:
                    return None
            else:
                return None
        
        return current
    
    def _generate_explanation(
        self, degradation_score: float, risk_changes: List[Dict[str, Any]], time_span: int
    ) -> str:
        """Generate educational explanation."""
        if degradation_score < 20:
            return (
                f"Configuration drift analysis over {time_span} days shows minimal degradation. "
                "Your security posture has been maintained relatively well. Continue monitoring "
                "for any significant changes."
            )
        elif degradation_score < 50:
            return (
                f"Over {time_span} days, configuration drift analysis detected moderate degradation "
                "in security settings. Several changes have reduced the security posture. "
                f"Found {len(risk_changes)} security-relevant changes. Review recommended changes."
            )
        else:
            return (
                f"Configuration drift analysis reveals significant security degradation over "
                f"{time_span} days. Multiple security settings have been weakened or disabled. "
                f"Found {len(risk_changes)} high-risk changes. Immediate review and remediation "
                "recommended."
            )
    
    def _generate_recommendations(self, risk_changes: List[Dict[str, Any]]) -> List[str]:
        """Generate remediation recommendations."""
        recommendations = []
        
        high_risk = [c for c in risk_changes if c.get("risk_level") == "high"]
        if high_risk:
            recommendations.append(
                f"Urgent: Review and revert {len(high_risk)} high-risk configuration changes"
            )
            recommendations.append("Implement configuration change reviews before deployment")
        
        if risk_changes:
            recommendations.append("Establish a configuration baseline and track changes")
            recommendations.append("Implement automated security configuration scanning in CI/CD")
            recommendations.append(
                "Create alerts for security-relevant configuration changes"
            )
        
        return recommendations
