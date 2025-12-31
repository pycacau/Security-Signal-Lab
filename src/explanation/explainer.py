"""Risk explanation generator."""

from typing import Dict, Any
from src.core.models import SecuritySignal


class RiskExplainer:
    """Generates educational explanations for security signals."""
    
    def explain(self, signal: SecuritySignal) -> Dict[str, Any]:
        """
        Generate comprehensive explanation for a security signal.
        
        Args:
            signal: SecuritySignal to explain
        
        Returns:
            Dictionary with explanation details
        """
        explanation = {
            "signal_id": signal.id,
            "title": signal.title,
            "risk_level": signal.risk_level.value,
            "risk_score": signal.risk_score,
            "description": signal.description,
            "detailed_explanation": self._generate_detailed_explanation(signal),
            "why_this_matters": self._explain_why_it_matters(signal),
            "real_world_impact": self._explain_real_world_impact(signal),
            "mitigation_steps": self._generate_mitigation_steps(signal),
            "learning_path": signal.learning_path or [],
            "references": signal.references or [],
        }
        
        return explanation
    
    def _generate_detailed_explanation(self, signal: SecuritySignal) -> str:
        """Generate detailed explanation."""
        base_explanation = signal.explanation or signal.description
        
        # Enhance with risk level context
        risk_context = {
            "low": "While this is a lower-risk issue, it still represents a security anti-pattern that should be addressed.",
            "medium": "This is a moderate security concern that could lead to vulnerabilities if left unaddressed.",
            "high": "This is a significant security risk that requires immediate attention.",
            "critical": "This is a critical security issue that poses immediate danger and must be remediated urgently.",
        }
        
        context = risk_context.get(signal.risk_level.value, "")
        
        return f"{base_explanation}\n\n{context}"
    
    def _explain_why_it_matters(self, signal: SecuritySignal) -> str:
        """Explain why this signal matters."""
        explanations = {
            "code_pattern": (
                "Code patterns are the foundation of your application's security. Patterns like this "
                "often lead to actual vulnerabilities when combined with other issues or when "
                "attackers discover them. Early detection prevents future exploitation."
            ),
            "config_issue": (
                "Configuration issues can affect your entire application or infrastructure. They're "
                "often easier to exploit than code vulnerabilities because they don't require code "
                "access. A single misconfiguration can expose your entire system."
            ),
            "behavior_anomaly": (
                "Behavioral anomalies often indicate active security threats or system misuse. "
                "These patterns, when detected early, can prevent full-scale attacks and data breaches."
            ),
            "drift_degradation": (
                "Configuration drift represents the gradual weakening of security over time. While "
                "individual changes might seem minor, the cumulative effect can create serious "
                "vulnerabilities that are hard to trace back to their origins."
            ),
        }
        
        return explanations.get(
            signal.signal_type.value,
            "This security signal indicates a potential risk that should be investigated and addressed."
        )
    
    def _explain_real_world_impact(self, signal: SecuritySignal) -> str:
        """Explain real-world impact with examples."""
        impacts = {
            "hardcoded_credentials": (
                "Real-world impact: In 2019, a major company exposed API keys in their public "
                "GitHub repository, leading to unauthorized access and data breach. Hardcoded "
                "credentials are one of the most common causes of security incidents."
            ),
            "sql_injection_risk": (
                "Real-world impact: SQL injection remains one of the top OWASP vulnerabilities. "
                "Organizations have lost millions of dollars and customer trust due to SQL injection "
                "attacks that could have been prevented with parameterized queries."
            ),
            "weak_auth": (
                "Real-world impact: Weak authentication mechanisms enable brute force attacks, "
                "account takeovers, and unauthorized access. Many high-profile breaches started with "
                "weak authentication that allowed attackers initial access to systems."
            ),
        }
        
        # Try to match by pattern in context
        pattern = signal.context.get("pattern", "")
        return impacts.get(pattern, "This type of security issue has been involved in numerous real-world security incidents.")
    
    def _generate_mitigation_steps(self, signal: SecuritySignal) -> list[str]:
        """Generate step-by-step mitigation guidance."""
        pattern = signal.context.get("pattern", "")
        
        mitigation_guides = {
            "hardcoded_credentials": [
                "Remove hardcoded credentials from source code immediately",
                "Use environment variables for sensitive configuration",
                "Implement a secrets management system (e.g., HashiCorp Vault, AWS Secrets Manager)",
                "Rotate any credentials that were hardcoded",
                "Add pre-commit hooks to prevent future hardcoded secrets",
            ],
            "weak_auth": [
                "Replace simple equality checks with secure password hashing (bcrypt, argon2)",
                "Implement rate limiting on authentication endpoints",
                "Add account lockout mechanisms after failed attempts",
                "Consider implementing multi-factor authentication (MFA)",
                "Use OAuth2 or similar industry-standard authentication protocols",
            ],
            "sql_injection_risk": [
                "Replace string concatenation with parameterized queries",
                "Use an ORM with built-in SQL injection protection",
                "Validate and sanitize all user input",
                "Implement least privilege database access",
                "Conduct security code review for all database queries",
            ],
        }
        
        return mitigation_guides.get(
            pattern,
            [
                "Review the detected security pattern",
                "Research secure alternatives for this pattern",
                "Implement recommended security controls",
                "Test the security improvements",
                "Document the changes for team knowledge",
            ],
        )
