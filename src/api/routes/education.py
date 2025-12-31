"""Educational API routes."""

from fastapi import APIRouter
from typing import List
from src.core.models import SecuritySignal
from src.explanation import RiskExplainer, RiskScorer, LearningPathGenerator
from src.correlator import RiskCorrelator, RiskPathTracker

router = APIRouter(prefix="/education", tags=["education"])


@router.get("/explain/{signal_id}")
async def explain_signal(signal: SecuritySignal):
    """
    Get detailed educational explanation for a security signal.
    
    Returns comprehensive explanation including why it matters,
    real-world impact, and mitigation steps.
    """
    explainer = RiskExplainer()
    explanation = explainer.explain(signal)
    return explanation


@router.post("/score")
async def calculate_risk_score(signals: List[SecuritySignal]):
    """
    Calculate composite risk score from multiple signals.
    
    Provides weighted risk scoring with breakdown by risk level.
    """
    scorer = RiskScorer()
    score = scorer.calculate_composite_score(signals)
    return score


@router.post("/learning-path")
async def generate_learning_path(signals: List[SecuritySignal]):
    """
    Generate personalized learning path based on detected signals.
    
    Creates educational modules tailored to the security issues found.
    """
    generator = LearningPathGenerator()
    path = generator.generate_path(signals)
    return path


@router.post("/correlate")
async def correlate_risks(historical_data: dict):
    """
    Correlate risks from historical data.
    
    Identifies patterns and trajectories in security risk over time.
    """
    correlator = RiskCorrelator()
    correlation = correlator.correlate(historical_data)
    return correlation


@router.post("/track-path")
async def track_risk_path(signals: List[SecuritySignal]):
    """
    Track how a system moves toward increased risk.
    
    Visualizes the path from secure state to risky state.
    """
    tracker = RiskPathTracker()
    path = tracker.track_path(signals)
    return path
