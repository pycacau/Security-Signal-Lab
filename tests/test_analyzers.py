"""Tests for analyzers."""

import pytest
from datetime import datetime, timedelta
from src.analyzers import ConfigDriftAnalyzer
from src.core.models import DriftAnalysis


def test_drift_analyzer_degradation():
    """Test configuration drift detection."""
    analyzer = ConfigDriftAnalyzer()
    
    baseline = {
        "auth": {"require_mfa": True},
        "ssl": {"verify": True},
    }
    
    current = {
        "auth": {"require_mfa": False},  # Degradado
        "ssl": {"verify": False},  # Degradado
    }
    
    drift = analyzer.analyze_drift(baseline, current)
    
    assert isinstance(drift, DriftAnalysis)
    assert drift.degradation_score > 0
    assert len(drift.risk_changes) > 0


def test_drift_analyzer_no_degradation():
    """Test drift analyzer with no degradation."""
    analyzer = ConfigDriftAnalyzer()
    
    baseline = {"auth": {"require_mfa": True}}
    current = {"auth": {"require_mfa": True}}
    
    drift = analyzer.analyze_drift(baseline, current)
    
    assert drift.degradation_score == 0.0 or drift.degradation_score < 20
