"""Core data models using Pydantic."""

from datetime import datetime
from enum import Enum
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    """Risk level enumeration."""
    
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class SignalType(str, Enum):
    """Types of security signals."""
    
    CODE_PATTERN = "code_pattern"
    CONFIG_ISSUE = "config_issue"
    BEHAVIOR_ANOMALY = "behavior_anomaly"
    DRIFT_DEGRADATION = "drift_degradation"
    TEMPORAL_PATTERN = "temporal_pattern"


class SecuritySignal(BaseModel):
    """Base model for a security signal."""
    
    id: Optional[str] = None
    signal_type: SignalType
    risk_level: RiskLevel
    risk_score: float = Field(ge=0, le=100, description="Risk score from 0 to 100")
    title: str
    description: str
    context: Dict[str, Any] = Field(default_factory=dict)
    detected_at: datetime = Field(default_factory=datetime.now)
    source: Optional[str] = None  # e.g., file path, endpoint, etc.
    
    # Educational fields
    explanation: Optional[str] = None
    learning_path: Optional[List[str]] = None
    references: Optional[List[str]] = None
    similar_vulnerabilities: Optional[List[str]] = None
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "signal_type": "code_pattern",
                "risk_level": "medium",
                "risk_score": 65.5,
                "title": "Weak Authentication Pattern Detected",
                "description": "Hardcoded credentials pattern found in authentication function",
                "context": {
                    "file": "auth.py",
                    "line": 42,
                    "pattern": "hardcoded_credentials"
                },
                "explanation": "Hardcoded credentials are a security anti-pattern...",
                "learning_path": [
                    "Learn about authentication best practices",
                    "Understand credential management",
                    "Study OWASP Top 10"
                ]
            }
        }
    }


class DriftAnalysis(BaseModel):
    """Model for configuration drift analysis."""
    
    baseline_snapshot: Dict[str, Any]
    current_snapshot: Dict[str, Any]
    degradation_score: float = Field(ge=0, le=100)
    risk_changes: List[Dict[str, Any]] = Field(default_factory=list)
    time_span_days: int
    analyzed_at: datetime = Field(default_factory=datetime.now)
    
    # Educational
    explanation: str
    recommendations: List[str] = Field(default_factory=list)


class RiskCorrelation(BaseModel):
    """Model for risk correlation analysis."""
    
    pattern_id: str
    pattern_name: str
    risk_trajectory: List[float] = Field(default_factory=list)
    contributing_factors: List[str] = Field(default_factory=list)
    correlation_strength: float = Field(ge=0, le=1)
    timeline: List[datetime] = Field(default_factory=list)
    
    # Educational
    explanation: str
    intervention_points: List[Dict[str, Any]] = Field(default_factory=list)


class AnalysisRequest(BaseModel):
    """Request model for analysis."""
    
    source_type: str  # "code", "config", "behavior"
    content: Optional[str] = None
    config_data: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None


class AnalysisResponse(BaseModel):
    """Response model for analysis."""
    
    analysis_id: str
    signals: List[SecuritySignal] = Field(default_factory=list)
    summary: Dict[str, Any]
    analyzed_at: datetime = Field(default_factory=datetime.now)
    processing_time_ms: float
