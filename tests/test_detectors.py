"""Tests for security signal detectors."""

import pytest
from src.detectors import CodeDetector, ConfigDetector
from src.core.models import SignalType


def test_code_detector_hardcoded_credentials():
    """Test detection of hardcoded credentials."""
    detector = CodeDetector()
    code = 'password = "admin123"'
    
    signals = detector.detect(code)
    
    assert len(signals) > 0
    assert any(s.signal_type == SignalType.CODE_PATTERN for s in signals)
    assert any("hardcoded" in s.title.lower() or "credential" in s.title.lower() for s in signals)


def test_code_detector_sql_injection():
    """Test detection of SQL injection patterns."""
    detector = CodeDetector()
    code = 'query = "SELECT * FROM users WHERE id = " + user_id'
    
    signals = detector.detect(code)
    
    assert len(signals) > 0
    assert any("sql" in s.title.lower() for s in signals)


def test_config_detector_disabled_ssl():
    """Test detection of disabled SSL verification."""
    detector = ConfigDetector()
    config = {"ssl": {"verify": False}}
    
    signals = detector.detect(config)
    
    assert len(signals) > 0
    assert any("ssl" in s.title.lower() for s in signals)


def test_config_detector_permissive_cors():
    """Test detection of permissive CORS."""
    detector = ConfigDetector()
    config = {"cors": {"allowed_origins": ["*"]}}
    
    signals = detector.detect(config)
    
    assert len(signals) > 0
    assert any("cors" in s.title.lower() for s in signals)


def test_detector_supported_patterns():
    """Test that detectors return supported patterns."""
    code_detector = CodeDetector()
    config_detector = ConfigDetector()
    
    code_patterns = code_detector.get_supported_patterns()
    config_patterns = config_detector.get_supported_patterns()
    
    assert len(code_patterns) > 0
    assert len(config_patterns) > 0
    assert "hardcoded_credentials" in code_patterns
