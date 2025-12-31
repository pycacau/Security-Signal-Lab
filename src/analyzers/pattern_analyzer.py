"""Pattern analysis for security signals."""

from typing import List, Dict, Any
from collections import Counter
from src.core.models import SecuritySignal


class PatternAnalyzer:
    """Analyzes patterns across multiple security signals."""
    
    def analyze_patterns(self, signals: List[SecuritySignal]) -> Dict[str, Any]:
        """
        Analyze patterns in security signals.
        
        Args:
            signals: List of security signals
        
        Returns:
            Dictionary with pattern analysis results
        """
        if not signals:
            return {
                "patterns": [],
                "most_common": [],
                "correlations": {},
            }
        
        # Analyze signal types
        signal_types = Counter(s.signal_type.value for s in signals)
        
        # Analyze risk levels
        risk_levels = Counter(s.risk_level.value for s in signals)
        
        # Analyze patterns by source
        sources = Counter(s.source for s in signals if s.source)
        
        # Find recurring patterns
        recurring = self._find_recurring_patterns(signals)
        
        return {
            "total_signals": len(signals),
            "signal_type_distribution": dict(signal_types),
            "risk_level_distribution": dict(risk_levels),
            "source_distribution": dict(sources),
            "recurring_patterns": recurring,
            "most_common_patterns": signal_types.most_common(5),
            "high_risk_signals": [
                {
                    "title": s.title,
                    "risk_score": s.risk_score,
                    "source": s.source,
                }
                for s in signals
                if s.risk_score >= 70
            ],
        }
    
    def _find_recurring_patterns(
        self, signals: List[SecuritySignal]
    ) -> List[Dict[str, Any]]:
        """Find patterns that occur multiple times."""
        pattern_counts: Dict[str, Dict[str, Any]] = {}
        
        for signal in signals:
            pattern_key = signal.title.lower()
            
            if pattern_key not in pattern_counts:
                pattern_counts[pattern_key] = {
                    "pattern": signal.title,
                    "count": 0,
                    "avg_risk": 0.0,
                    "sources": set(),
                }
            
            pattern_counts[pattern_key]["count"] += 1
            pattern_counts[pattern_key]["sources"].add(signal.source or "unknown")
        
        # Calculate averages and format
        recurring = []
        for pattern_key, data in pattern_counts.items():
            if data["count"] > 1:  # Recurring pattern
                recurring.append({
                    "pattern": data["pattern"],
                    "occurrence_count": data["count"],
                    "sources": list(data["sources"]),
                })
        
        return sorted(recurring, key=lambda x: x["occurrence_count"], reverse=True)
