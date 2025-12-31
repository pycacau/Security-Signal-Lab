"""Configuration analysis detector for security signals."""

from typing import List, Dict, Any
from src.core.models import SecuritySignal, RiskLevel, SignalType
from src.detectors.base import BaseDetector


class ConfigDetector(BaseDetector):
    """Detects security signals in configuration files."""
    
    # Security-sensitive configuration patterns
    RISKY_CONFIGS = {
        "disabled_ssl_verification": {
            "paths": ["verify_ssl", "ssl_verify", "verify", "disable_ssl_check"],
            "risky_values": [False, "false", "no", "0"],
            "risk_score": 85.0,
        },
        "weak_encryption": {
            "paths": ["encryption", "cipher", "ssl_protocol"],
            "risky_values": ["des", "md5", "sha1", "ssl3", "tls1.0", "tls1.1"],
            "risk_score": 70.0,
        },
        "exposed_secrets": {
            "paths": ["api_key", "secret", "password", "token"],
            "risky_values": None,  # Any value is risky if exposed
            "risk_score": 90.0,
        },
        "permissive_cors": {
            "paths": ["cors_origin", "allowed_origins", "access_control_allow_origin"],
            "risky_values": ["*", ["*"]],
            "risk_score": 60.0,
        },
        "disabled_auth": {
            "paths": ["require_auth", "authentication", "auth_required"],
            "risky_values": [False, "false", "no", "disabled"],
            "risk_score": 95.0,
        },
        "debug_enabled": {
            "paths": ["debug", "DEBUG", "debug_mode"],
            "risky_values": [True, "true", "yes", "enabled"],
            "risk_score": 40.0,
        },
        "weak_session": {
            "paths": ["session_timeout", "session_max_age", "session_duration"],
            "check_func": lambda x: isinstance(x, (int, float)) and x > 86400,  # > 24h
            "risk_score": 50.0,
        },
    }
    
    def __init__(self):
        """Initialize config detector."""
        super().__init__("ConfigDetector")
    
    def detect(self, source: Dict[str, Any], **kwargs) -> List[SecuritySignal]:
        """
        Detect security signals in configuration.
        
        Args:
            source: Configuration dictionary
            **kwargs: Additional parameters
        
        Returns:
            List of detected security signals
        """
        signals = []
        config_path = kwargs.get("config_path", "unknown")
        
        for pattern_name, pattern_config in self.RISKY_CONFIGS.items():
            detected = self._check_config_pattern(source, pattern_name, pattern_config)
            if detected:
                risk_score = pattern_config["risk_score"]
                risk_level = self._calculate_risk_level(risk_score)
                
                explanation = self._generate_explanation(pattern_name)
                learning_path = self._get_learning_path(pattern_name)
                
                signal = self._create_signal(
                    signal_type=SignalType.CONFIG_ISSUE,
                    risk_level=risk_level,
                    risk_score=risk_score,
                    title=f"Insecure Configuration: {pattern_name.replace('_', ' ').title()}",
                    description=f"Risky configuration detected: {pattern_name}",
                    context=detected,
                    source=config_path,
                    explanation=explanation,
                    learning_path=learning_path,
                )
                signals.append(signal)
        
        return signals
    
    def _check_config_pattern(
        self, config: Dict[str, Any], pattern_name: str, pattern_config: Dict[str, Any]
    ) -> Dict[str, Any] | None:
        """Check if configuration matches a risky pattern."""
        found_paths = []
        
        # Buscar por paths específicos primeiro
        for path in pattern_config["paths"]:
            value = self._nested_get(config, path)
            if value is not None:
                risky_values = pattern_config.get("risky_values")
                check_func = pattern_config.get("check_func")
                
                if check_func and check_func(value):
                    found_paths.append({"path": path, "value": str(value)})
                elif risky_values and value in risky_values:
                    found_paths.append({"path": path, "value": str(value)})
                elif risky_values is None:  # Any value is risky
                    found_paths.append({"path": path, "value": "***"})
        
        # Se não encontrou, buscar recursivamente por chaves que correspondem
        if not found_paths:
            found_paths = self._recursive_search(config, pattern_config, "")
        
        if found_paths:
            return {
                "pattern": pattern_name,
                "found_configs": found_paths,
            }
        return None
    
    def _recursive_search(
        self, config: Dict[str, Any], pattern_config: Dict[str, Any], current_path: str = ""
    ) -> List[Dict[str, Any]]:
        """Busca recursiva por chaves que correspondem aos padrões."""
        found = []
        
        for key, value in config.items():
            path = f"{current_path}.{key}" if current_path else key
            
            # Verificar se a chave corresponde a algum padrão
            key_lower = key.lower()
            pattern_keys = [p.lower() for p in pattern_config["paths"]]
            
            if any(pattern_key in key_lower or key_lower in pattern_key for pattern_key in pattern_keys):
                risky_values = pattern_config.get("risky_values")
                check_func = pattern_config.get("check_func")
                
                if isinstance(value, dict):
                    # Continuar buscando recursivamente
                    found.extend(self._recursive_search(value, pattern_config, path))
                else:
                    # Verificar o valor
                    if check_func and check_func(value):
                        found.append({"path": path, "value": str(value)})
                    elif risky_values and value in risky_values:
                        found.append({"path": path, "value": str(value)})
                    elif risky_values is None:  # Any value is risky
                        found.append({"path": path, "value": "***"})
            elif isinstance(value, dict):
                # Continuar buscando recursivamente
                found.extend(self._recursive_search(value, pattern_config, path))
        
        return found
    
    def _nested_get(self, config: Dict[str, Any], path: str) -> Any:
        """Get nested configuration value by dot-notation path."""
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
    
    def get_supported_patterns(self) -> List[str]:
        """Return list of supported patterns."""
        return list(self.RISKY_CONFIGS.keys())
    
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
    
    def _generate_explanation(self, pattern_name: str) -> str:
        """Generate educational explanation."""
        explanations = {
            "disabled_ssl_verification": (
                "Disabling SSL verification makes your application vulnerable to man-in-the-middle "
                "attacks. Always verify SSL certificates in production. If you're having certificate "
                "issues, fix the root cause rather than disabling verification."
            ),
            "weak_encryption": (
                "Using weak encryption algorithms like DES, MD5, or old SSL/TLS versions exposes your "
                "data to attacks. Use modern, strong encryption (AES-256, SHA-256, TLS 1.2+) for all "
                "security-sensitive operations."
            ),
            "exposed_secrets": (
                "Secrets in configuration files can be exposed through source code repositories, "
                "log files, or deployment artifacts. Use environment variables, secret management "
                "systems, or encrypted configuration storage instead."
            ),
            "permissive_cors": (
                "Allowing all origins (*) in CORS configuration enables any website to make requests "
                "to your API, potentially exposing sensitive data. Configure CORS to allow only "
                "specific, trusted origins."
            ),
            "disabled_auth": (
                "Disabling authentication leaves your application completely unprotected. This is an "
                "extremely critical security risk. All endpoints should require proper authentication "
                "and authorization."
            ),
            "debug_enabled": (
                "Debug mode in production can expose sensitive information, error details, and "
                "internal application structure to attackers. Always disable debug mode in production."
            ),
            "weak_session": (
                "Very long session timeouts increase the risk of session hijacking. If a session "
                "token is stolen, attackers have extended access. Use reasonable session timeouts "
                "(typically 1-8 hours) and implement session refresh mechanisms."
            ),
        }
        return explanations.get(
            pattern_name,
            "Insecure configuration detected. Review security best practices for this setting."
        )
    
    def _get_learning_path(self, pattern_name: str) -> List[str]:
        """Get learning path recommendations."""
        return [
            "Study secure configuration management",
            "Learn about the security implications of this setting",
            "Review OWASP Secure Configuration Guide",
            "Practice implementing secure configurations",
        ]
