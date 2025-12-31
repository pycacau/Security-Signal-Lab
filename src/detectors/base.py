"""Base class for security signal detectors."""

from abc import ABC, abstractmethod
from typing import List
from src.core.models import SecuritySignal


class BaseDetector(ABC):
    """Abstract base class for all security signal detectors."""
    
    def __init__(self, name: str):
        """Initialize detector with a name."""
        self.name = name
    
    @abstractmethod
    def detect(self, source: str | dict, **kwargs) -> List[SecuritySignal]:
        """
        Detect security signals in the given source.
        
        Args:
            source: The source to analyze (code string, config dict, etc.)
            **kwargs: Additional parameters specific to the detector
        
        Returns:
            List of detected security signals
        """
        pass
    
    @abstractmethod
    def get_supported_patterns(self) -> List[str]:
        """Return list of security patterns this detector can identify."""
        pass
    
    def _create_signal(
        self,
        signal_type: str,
        risk_level: str,
        risk_score: float,
        title: str,
        description: str,
        **kwargs
    ) -> SecuritySignal:
        """Helper method to create a SecuritySignal."""
        return SecuritySignal(
            signal_type=signal_type,
            risk_level=risk_level,
            risk_score=risk_score,
            title=title,
            description=description,
            context=kwargs.get("context", {}),
            source=kwargs.get("source"),
            explanation=kwargs.get("explanation"),
            learning_path=kwargs.get("learning_path"),
            references=kwargs.get("references"),
            similar_vulnerabilities=kwargs.get("similar_vulnerabilities"),
        )
