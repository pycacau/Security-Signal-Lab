"""Learning path generator for educational purposes."""

from typing import List, Dict, Any
from src.core.models import SecuritySignal


class LearningPathGenerator:
    """Generates personalized learning paths based on detected signals."""
    
    def generate_path(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """
        Generate learning path based on detected signals.
        
        Args:
            signals: List of security signals
        
        Returns:
            Dictionary with learning path structure
        """
        # Group signals by type
        signal_types = {}
        for signal in signals:
            signal_type = signal.signal_type.value
            if signal_type not in signal_types:
                signal_types[signal_type] = []
            signal_types[signal_type].append(signal)
        
        # Generate modules based on detected patterns
        modules = []
        
        if "code_pattern" in signal_types:
            modules.append(self._create_code_security_module(signal_types["code_pattern"]))
        
        if "config_issue" in signal_types:
            modules.append(self._create_config_security_module(signal_types["config_issue"]))
        
        if "behavior_anomaly" in signal_types:
            modules.append(self._create_behavior_security_module(signal_types["behavior_anomaly"]))
        
        # Add foundational modules
        if not modules:
            modules.append(self._create_foundational_module())
        
        return {
            "learning_path": modules,
            "estimated_hours": sum(m.get("estimated_hours", 2) for m in modules),
            "difficulty_level": self._determine_difficulty(signals),
            "recommended_order": list(range(len(modules))),
        }
    
    def _create_code_security_module(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """Create learning module for code security."""
        patterns = set()
        for signal in signals:
            pattern = signal.context.get("pattern", "")
            if pattern:
                patterns.add(pattern)
        
        return {
            "module_name": "Secure Coding Practices",
            "description": "Learn about secure coding and common security anti-patterns",
            "topics": [
                "OWASP Top 10 vulnerabilities",
                "Input validation and sanitization",
                "Authentication and authorization best practices",
                "Secure password handling",
                "SQL injection prevention",
                "Cross-site scripting (XSS) prevention",
            ],
            "detected_patterns": list(patterns),
            "estimated_hours": 4,
            "resources": [
                "https://owasp.org/www-project-top-ten/",
                "https://cwe.mitre.org/",
                "Secure Coding Guidelines",
            ],
        }
    
    def _create_config_security_module(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """Create learning module for configuration security."""
        return {
            "module_name": "Secure Configuration Management",
            "description": "Learn about secure configuration practices",
            "topics": [
                "Configuration security principles",
                "Secret management",
                "SSL/TLS configuration",
                "CORS and access control",
                "Environment-specific configurations",
            ],
            "estimated_hours": 3,
            "resources": [
                "OWASP Secure Configuration Guide",
                "NIST Configuration Management",
            ],
        }
    
    def _create_behavior_security_module(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """Create learning module for behavioral security."""
        return {
            "module_name": "Security Monitoring and Anomaly Detection",
            "description": "Learn about detecting and responding to security anomalies",
            "topics": [
                "Security monitoring fundamentals",
                "Anomaly detection patterns",
                "Incident response procedures",
                "Log analysis for security",
            ],
            "estimated_hours": 3,
            "resources": [
                "Security Operations Guide",
                "Incident Response Playbooks",
            ],
        }
    
    def _create_foundational_module(self) -> Dict[str, Any]:
        """Create foundational security module."""
        return {
            "module_name": "Security Fundamentals",
            "description": "Build foundational security knowledge",
            "topics": [
                "Security principles and concepts",
                "Common vulnerabilities",
                "Defense in depth",
                "Security development lifecycle",
            ],
            "estimated_hours": 5,
            "resources": [
                "Security Fundamentals Course",
                "OWASP Web Security Guide",
            ],
        }
    
    def _determine_difficulty(self, signals: List[SecuritySignal]) -> str:
        """Determine difficulty level based on signals."""
        if not signals:
            return "beginner"
        
        high_risk_count = sum(1 for s in signals if s.risk_score >= 70)
        
        if high_risk_count > 5:
            return "advanced"
        elif high_risk_count > 2:
            return "intermediate"
        else:
            return "beginner"
