"""Behavioral analysis detector for security signals."""

from typing import List, Dict, Any
from datetime import datetime
from src.core.models import SecuritySignal, RiskLevel, SignalType
from src.detectors.base import BaseDetector


class BehaviorDetector(BaseDetector):
    """Detects security signals based on behavioral patterns."""
    
    def __init__(self):
        """Initialize behavior detector."""
        super().__init__("BehaviorDetector")
    
    def detect(self, source: Dict[str, Any], **kwargs) -> List[SecuritySignal]:
        """
        Detect security signals from behavioral data.
        
        Args:
            source: Behavioral data (e.g., API logs, access patterns)
            **kwargs: Additional parameters
        
        Returns:
            List of detected security signals
        """
        signals = []
        
        # Analyze authentication failures
        auth_failures = source.get("auth_failures", [])
        if len(auth_failures) > 10:  # Threshold for brute force detection
            signal = self._create_signal(
                signal_type=SignalType.BEHAVIOR_ANOMALY,
                risk_level=RiskLevel.MEDIUM,
                risk_score=60.0,
                title="Potential Brute Force Attack Pattern",
                description=f"High number of authentication failures detected: {len(auth_failures)}",
                context={
                    "failure_count": len(auth_failures),
                    "time_window": kwargs.get("time_window", "unknown"),
                },
                explanation=(
                    "A high number of authentication failures in a short time period may indicate "
                    "a brute force attack. Implement rate limiting, account lockout mechanisms, and "
                    "consider implementing CAPTCHA after multiple failed attempts."
                ),
                learning_path=[
                    "Learn about brute force attack patterns",
                    "Study rate limiting and throttling",
                    "Understand account lockout strategies",
                ],
            )
            signals.append(signal)
        
        # Analyze unusual access patterns
        unusual_access = source.get("unusual_access", [])
        if unusual_access:
            signal = self._create_signal(
                signal_type=SignalType.BEHAVIOR_ANOMALY,
                risk_level=RiskLevel.LOW,
                risk_score=45.0,
                title="Unusual Access Pattern Detected",
                description="Unusual access patterns detected in system behavior",
                context={"patterns": unusual_access},
                explanation=(
                    "Unusual access patterns may indicate unauthorized access attempts or compromised "
                    "accounts. Monitor these patterns and implement anomaly detection systems."
                ),
            )
            signals.append(signal)
        
        return signals
    
    def get_supported_patterns(self) -> List[str]:
        """Return list of supported patterns."""
        return [
            "brute_force_attempts",
            "unusual_access_patterns",
            "privilege_escalation_attempts",
            "data_exfiltration_patterns",
        ]
