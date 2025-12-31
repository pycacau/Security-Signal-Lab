"""Signals API routes."""

from fastapi import APIRouter
from typing import List
from src.core.models import SecuritySignal, DriftAnalysis
from src.analyzers import ConfigDriftAnalyzer, TemporalAnalyzer, PatternAnalyzer
from datetime import datetime, timedelta

router = APIRouter(prefix="/signals", tags=["signals"])


@router.post("/drift", response_model=DriftAnalysis)
async def analyze_config_drift(
    baseline: dict,
    current: dict,
    baseline_date: datetime | None = None,
    current_date: datetime | None = None,
):
    """
    Analyze configuration drift between two snapshots.
    
    This endpoint helps identify how security configurations degrade over time.
    """
    analyzer = ConfigDriftAnalyzer()
    
    drift = analyzer.analyze_drift(
        baseline=baseline,
        current=current,
        baseline_date=baseline_date,
        current_date=current_date,
    )
    
    return drift


@router.post("/temporal")
async def analyze_temporal_patterns(
    signals: List[SecuritySignal],
    window_days: int = 30,
):
    """
    Analyze temporal patterns in security signals.
    
    Identifies trends and risk trajectories over time.
    """
    analyzer = TemporalAnalyzer()
    
    result = analyzer.analyze_temporal_patterns(signals, window_days)
    
    return result


@router.post("/patterns")
async def analyze_patterns(signals: List[SecuritySignal]):
    """
    Analyze patterns across multiple security signals.
    
    Identifies recurring patterns and correlations.
    """
    analyzer = PatternAnalyzer()
    
    result = analyzer.analyze_patterns(signals)
    
    return result
