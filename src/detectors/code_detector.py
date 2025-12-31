"""Code analysis detector for security signals."""

import re
import ast
from typing import List
from src.core.models import SecuritySignal, RiskLevel, SignalType
from src.detectors.base import BaseDetector


class CodeDetector(BaseDetector):
    """Detects security signals in source code."""
    
    # Patterns to detect (pre-vulnerabilities)
    PATTERNS = {
        "hardcoded_credentials": {
            "regex": r"(password|passwd|pwd|secret|key|token)\s*=\s*['\"]([^'\"]+)['\"]",
            "risk_score": 75.0,
            "description": "Hardcoded credentials found",
        },
        "weak_auth": {
            "regex": r"if\s+.*==\s*['\"].*['\"]",
            "risk_score": 65.0,
            "description": "Simple equality check for authentication",
        },
        "sql_injection_risk": {
            "regex": r"query\s*=\s*.*\+.*|query\s*=\s*f['\"].*\{.*\}",
            "risk_score": 80.0,
            "description": "String concatenation in SQL queries",
        },
        "eval_usage": {
            "regex": r"\beval\s*\(",
            "risk_score": 90.0,
            "description": "Use of eval() function",
        },
        "exec_usage": {
            "regex": r"\bexec\s*\(",
            "risk_score": 90.0,
            "description": "Use of exec() function",
        },
        "unsafe_deserialization": {
            "regex": r"pickle\.(load|loads)|yaml\.(load|safe_load)\s*\(",
            "risk_score": 70.0,
            "description": "Potentially unsafe deserialization",
        },
        "weak_random": {
            "regex": r"random\.(randint|choice|random)",
            "risk_score": 50.0,
            "description": "Use of weak random number generation",
        },
        "debug_mode": {
            "regex": r"debug\s*=\s*True|DEBUG\s*=\s*True",
            "risk_score": 40.0,
            "description": "Debug mode enabled",
        },
    }
    
    def __init__(self):
        """Initialize code detector."""
        super().__init__("CodeDetector")
        self.compiled_patterns = {
            name: re.compile(pattern["regex"], re.IGNORECASE | re.MULTILINE)
            for name, pattern in self.PATTERNS.items()
        }
    
    def detect(self, source: str, **kwargs) -> List[SecuritySignal]:
        """
        Detect security signals in code.
        
        Args:
            source: Source code to analyze
            **kwargs: Additional parameters (file_path, etc.)
        
        Returns:
            List of detected security signals
        """
        signals = []
        file_path = kwargs.get("file_path", "unknown")
        
        for pattern_name, pattern_info in self.PATTERNS.items():
            compiled_pattern = self.compiled_patterns[pattern_name]
            matches = compiled_pattern.finditer(source)
            
            for match in matches:
                line_number = source[:match.start()].count('\n') + 1
                context = {
                    "pattern": pattern_name,
                    "line": line_number,
                    "matched_text": match.group(0)[:100],  # Limit length
                }
                
                risk_score = pattern_info["risk_score"]
                risk_level = self._calculate_risk_level(risk_score)
                
                explanation = self._generate_explanation(pattern_name, context)
                learning_path = self._get_learning_path(pattern_name)
                references = self._get_references(pattern_name)
                
                signal = self._create_signal(
                    signal_type=SignalType.CODE_PATTERN,
                    risk_level=risk_level,
                    risk_score=risk_score,
                    title=f"{pattern_info['description']} Detected",
                    description=f"{pattern_info['description']} at line {line_number}",
                    context=context,
                    source=file_path,
                    explanation=explanation,
                    learning_path=learning_path,
                    references=references,
                )
                
                signals.append(signal)
        
        return signals
    
    def get_supported_patterns(self) -> List[str]:
        """Return list of supported patterns."""
        return list(self.PATTERNS.keys())
    
    def _calculate_risk_level(self, score: float) -> RiskLevel:
        """Calculate risk level from score."""
        if score >= 80:
            return RiskLevel.CRITICAL
        elif score >= 60:
            return RiskLevel.HIGH
        elif score >= 40:
            return RiskLevel.MEDIUM
        else:
            return RiskLevel.LOW
    
    def _generate_explanation(self, pattern_name: str, context: dict) -> str:
        """Generate educational explanation for detected pattern."""
        explanations = {
            "hardcoded_credentials": (
                "Hardcoded credentials are a serious security anti-pattern. They can be "
                "easily discovered in source code, version control, or compiled binaries. "
                "Use environment variables, secret management systems, or encrypted configuration "
                "files instead. This pattern often leads to credential exposure vulnerabilities."
            ),
            "weak_auth": (
                "Simple string equality checks for authentication are vulnerable to timing attacks "
                "and provide no protection against brute force. Use secure password hashing libraries "
                "like bcrypt or argon2, and implement rate limiting and account lockout mechanisms."
            ),
            "sql_injection_risk": (
                "String concatenation in SQL queries is the primary cause of SQL injection "
                "vulnerabilities. Use parameterized queries or ORMs with built-in protection. "
                "Never trust user input directly in database queries."
            ),
            "eval_usage": (
                "The eval() function executes arbitrary Python code, which is extremely dangerous "
                "if user input can influence it. This is a critical security risk that can lead to "
                "remote code execution. Use safer alternatives like ast.literal_eval() or proper "
                "parsing libraries."
            ),
            "exec_usage": (
                "Similar to eval(), exec() can execute arbitrary code and poses a critical security "
                "risk. Avoid using exec() with any user-controlled or untrusted input. Consider "
                "using safer code execution methods or refactoring to avoid dynamic code execution."
            ),
            "unsafe_deserialization": (
                "Unsafe deserialization can lead to arbitrary code execution. Use safe deserialization "
                "methods (like yaml.safe_load instead of yaml.load) and validate all deserialized data. "
                "Consider using JSON for data serialization when possible."
            ),
            "weak_random": (
                "Python's random module is not cryptographically secure and should not be used for "
                "security-sensitive operations like generating tokens, passwords, or session IDs. "
                "Use secrets module or cryptographic libraries for secure random number generation."
            ),
            "debug_mode": (
                "Debug mode enabled in production can expose sensitive information, stack traces, "
                "and internal application details to potential attackers. Always ensure debug mode "
                "is disabled in production environments."
            ),
        }
        return explanations.get(pattern_name, "Security pattern detected. Review security best practices.")
    
    def _get_learning_path(self, pattern_name: str) -> List[str]:
        """Get learning path recommendations."""
        return [
            f"Research '{pattern_name}' security anti-patterns",
            "Study OWASP Top 10 vulnerabilities",
            "Review secure coding guidelines for your language",
            "Practice implementing secure alternatives",
        ]
    
    def _get_references(self, pattern_name: str) -> List[str]:
        """Get references for further learning."""
        base_refs = [
            "https://owasp.org/www-project-top-ten/",
            "https://cwe.mitre.org/",
        ]
        
        specific_refs = {
            "hardcoded_credentials": ["https://cwe.mitre.org/data/definitions/798.html"],
            "weak_auth": ["https://cwe.mitre.org/data/definitions/307.html"],
            "sql_injection_risk": ["https://cwe.mitre.org/data/definitions/89.html"],
            "eval_usage": ["https://cwe.mitre.org/data/definitions/95.html"],
        }
        
        return base_refs + specific_refs.get(pattern_name, [])
