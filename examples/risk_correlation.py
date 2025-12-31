"""
Exemplo: Correlação de Riscos

Este exemplo demonstra como correlacionar riscos ao longo do tempo,
identificando padrões e trajetórias de risco.
"""

from src.correlator.risk_correlator import RiskCorrelator
from src.correlator.path_tracker import RiskPathTracker
from src.core.models import SecuritySignal, SignalType, RiskLevel
from datetime import datetime, timedelta


def exemplo_correlacao_riscos():
    """Demonstra correlação de riscos históricos."""
    
    print("=" * 70)
    print("EXEMPLO: Correlação de Riscos Temporais")
    print("=" * 70)
    
    # Simular histórico de sinais ao longo de 6 meses
    base_date = datetime.now() - timedelta(days=180)
    
    # Criar sinais históricos simulando degradação gradual
    signals = []
    
    # Mês 1-2: Alguns sinais menores
    for i in range(3):
        signals.append(
            SecuritySignal(
                signal_type=SignalType.CODE_PATTERN,
                risk_level=RiskLevel.LOW,
                risk_score=30.0 + i * 5,
                title="Debug mode enabled",
                description="Debug mode detected in configuration",
                detected_at=base_date + timedelta(days=i * 15),
            )
        )
    
    # Mês 3: Aumento de sinais
    for i in range(5):
        signals.append(
            SecuritySignal(
                signal_type=SignalType.CODE_PATTERN,
                risk_level=RiskLevel.MEDIUM,
                risk_score=50.0 + i * 3,
                title="Weak authentication pattern",
                description="Simple equality check for authentication",
                detected_at=base_date + timedelta(days=60 + i * 6),
            )
        )
    
    # Mês 4-5: Riscos altos começam a aparecer
    for i in range(4):
        signals.append(
            SecuritySignal(
                signal_type=SignalType.CODE_PATTERN,
                risk_level=RiskLevel.HIGH,
                risk_score=70.0 + i * 5,
                title="Hardcoded credentials pattern",
                description="Hardcoded credentials detected",
                detected_at=base_date + timedelta(days=120 + i * 10),
            )
        )
    
    # Mês 6: Riscos críticos
    signals.append(
        SecuritySignal(
            signal_type=SignalType.CONFIG_ISSUE,
            risk_level=RiskLevel.CRITICAL,
            risk_score=95.0,
            title="SSL verification disabled",
            description="SSL verification disabled in production",
            detected_at=base_date + timedelta(days=170),
        )
    )
    
    # Simular mudanças de configuração
    config_changes = [
        {
            "date": base_date + timedelta(days=30),
            "change": "Session timeout increased",
            "risk_score": 30.0,
            "risk_level": "low",
        },
        {
            "date": base_date + timedelta(days=60),
            "change": "MFA disabled",
            "risk_score": 75.0,
            "risk_level": "high",
        },
        {
            "date": base_date + timedelta(days=120),
            "change": "CORS set to *",
            "risk_score": 60.0,
            "risk_level": "medium",
        },
        {
            "date": base_date + timedelta(days=170),
            "change": "SSL verification disabled",
            "risk_score": 95.0,
            "risk_level": "critical",
        },
    ]
    
    # Simular commits
    commits = [
        {"date": base_date + timedelta(days=i * 7), "message": f"Feature update {i}"}
        for i in range(25)
    ]
    
    # Correlacionar riscos
    correlator = RiskCorrelator()
    
    historical_data = {
        "code_signals": signals,
        "config_changes": config_changes,
        "commits": commits,
    }
    
    print("\n🔍 Correlacionando riscos históricos...\n")
    
    correlation = correlator.correlate(historical_data)
    
    print(f"📊 Padrão Identificado: {correlation.pattern_name}")
    print(f"   ID do Padrão: {correlation.pattern_id}")
    print(f"   Força de Correlação: {correlation.correlation_strength:.2f}\n")
    
    print("📈 Trajetória de Risco:")
    if correlation.risk_trajectory:
        print(f"   Inicial: {correlation.risk_trajectory[0]:.1f}")
        print(f"   Final: {correlation.risk_trajectory[-1]:.1f}")
        print(f"   Tendência: {'⬆️ Aumentando' if correlation.risk_trajectory[-1] > correlation.risk_trajectory[0] else '⬇️ Diminuindo'}\n")
    
    print("🔗 Fatores Contribuintes:")
    for factor in correlation.contributing_factors:
        print(f"   • {factor}")
    
    print(f"\n💡 Explicação:")
    print(f"   {correlation.explanation}\n")
    
    if correlation.intervention_points:
        print("⏰ Pontos de Intervenção Identificados:")
        for point in correlation.intervention_points:
            print(f"   • {point['date'].strftime('%Y-%m-%d')}: {point['recommendation']}")
    
    print("\n" + "=" * 70)


def exemplo_rastreamento_caminho():
    """Demonstra rastreamento do caminho de risco."""
    
    print("\n" + "=" * 70)
    print("EXEMPLO: Rastreamento do Caminho de Risco")
    print("=" * 70)
    
    # Criar sinais que mostram um caminho claro
    base_date = datetime.now() - timedelta(days=90)
    
    signals = [
        SecuritySignal(
            signal_type=SignalType.CODE_PATTERN,
            risk_level=RiskLevel.LOW,
            risk_score=35.0,
            title="Debug mode enabled",
            detected_at=base_date,
            source="config.py",
        ),
        SecuritySignal(
            signal_type=SignalType.CODE_PATTERN,
            risk_level=RiskLevel.MEDIUM,
            risk_score=55.0,
            title="Weak authentication pattern",
            detected_at=base_date + timedelta(days=15),
            source="auth.py",
        ),
        SecuritySignal(
            signal_type=SignalType.CONFIG_ISSUE,
            risk_level=RiskLevel.MEDIUM,
            risk_score=65.0,
            title="Session timeout too long",
            detected_at=base_date + timedelta(days=30),
            source="config.json",
        ),
        SecuritySignal(
            signal_type=SignalType.CODE_PATTERN,
            risk_level=RiskLevel.HIGH,
            risk_score=75.0,
            title="Hardcoded credentials",
            detected_at=base_date + timedelta(days=45),
            source="secrets.py",
        ),
        SecuritySignal(
            signal_type=SignalType.CONFIG_ISSUE,
            risk_level=RiskLevel.CRITICAL,
            risk_score=90.0,
            title="SSL verification disabled",
            detected_at=base_date + timedelta(days=60),
            source="ssl_config.yaml",
        ),
    ]
    
    tracker = RiskPathTracker()
    
    print("\n🗺️  Rastreando caminho de risco...\n")
    
    path = tracker.track_path(signals)
    
    print(f"📍 Estado Atual: {path['current_state'].upper()}")
    print(f"   Caminho Detectado: {'Sim' if path['path_exists'] else 'Não'}\n")
    
    if path['steps']:
        print("👣 Passos no Caminho de Risco:\n")
        for step in path['steps']:
            print(f"  Passo {step['step_id']}: {step['description']}")
            print(f"    Risco Médio: {step['average_risk']:.1f}")
            print(f"    Primeira Detecção: {step['first_seen']}")
            print(f"    Última Detecção: {step['last_seen']}\n")
    
    if path.get('metrics'):
        metrics = path['metrics']
        print("📊 Métricas do Caminho:")
        print(f"   Total de Sinais: {metrics.get('total_signals', 0)}")
        print(f"   Risco Médio: {metrics.get('average_risk', 0):.1f}")
        print(f"   Risco Máximo: {metrics.get('max_risk', 0):.1f}")
        print(f"   Período: {metrics.get('time_span_days', 0)} dias")
    
    print("\n" + "=" * 70)
    print("\n💡 Lição: O caminho de risco mostra como pequenas decisões")
    print("   acumulam-se ao longo do tempo, criando vulnerabilidades sistêmicas.")
    print("   Identificar esses caminhos ajuda a prevenir problemas antes")
    print("   que se tornem críticos.")


if __name__ == "__main__":
    exemplo_correlacao_riscos()
    exemplo_rastreamento_caminho()
