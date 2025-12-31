"""Analysis API routes."""

import time
import uuid
from fastapi import APIRouter, HTTPException
from src.core.models import AnalysisRequest, AnalysisResponse
from src.detectors import CodeDetector, ConfigDetector, BehaviorDetector

router = APIRouter(prefix="/analysis", tags=["analysis"])


@router.post("/", response_model=AnalysisResponse)
async def analyze_security(request: AnalysisRequest):
    """
    Analyze source code, configuration, or behavior for security signals.
    
    This endpoint accepts various types of inputs and returns detected
    security signals with educational explanations.
    """
    start_time = time.time()
    analysis_id = str(uuid.uuid4())
    
    signals = []
    
    try:
        if request.source_type == "code":
            if not request.content:
                raise HTTPException(status_code=400, detail="Content required for code analysis")
            
            detector = CodeDetector()
            signals = detector.detect(
                request.content,
                file_path=request.metadata.get("file_path") if request.metadata else None,
            )
        
        elif request.source_type == "config":
            if not request.config_data:
                raise HTTPException(status_code=400, detail="config_data required for config analysis")
            
            detector = ConfigDetector()
            signals = detector.detect(
                request.config_data,
                config_path=request.metadata.get("config_path") if request.metadata else None,
            )
        
        elif request.source_type == "behavior":
            if not request.config_data:  # Using config_data as behavior data
                raise HTTPException(status_code=400, detail="Behavior data required")
            
            detector = BehaviorDetector()
            signals = detector.detect(request.config_data)
        
        else:
            raise HTTPException(status_code=400, detail=f"Unsupported source_type: {request.source_type}")
        
        processing_time = (time.time() - start_time) * 1000  # Convert to milliseconds
        
        # Calculate summary
        summary = {
            "total_signals": len(signals),
            "risk_levels": {
                "critical": sum(1 for s in signals if s.risk_level.value == "critical"),
                "high": sum(1 for s in signals if s.risk_level.value == "high"),
                "medium": sum(1 for s in signals if s.risk_level.value == "medium"),
                "low": sum(1 for s in signals if s.risk_level.value == "low"),
            },
            "average_risk_score": sum(s.risk_score for s in signals) / len(signals) if signals else 0.0,
        }
        
        return AnalysisResponse(
            analysis_id=analysis_id,
            signals=signals,
            summary=summary,
            processing_time_ms=round(processing_time, 2),
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")
