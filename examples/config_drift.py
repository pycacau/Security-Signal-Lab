"""
Exemplo: Análise de Drift de Configuração

Este exemplo demonstra como detectar degradação gradual de segurança
através da análise de configuração ao longo do tempo.
"""

from src.analyzers.drift_analyzer import ConfigDriftAnalyzer
from datetime import datetime, timedelta


def exemplo_config_drift():
    """Demonstra análise de drift de configuração."""
    
    print("=" * 70)
    print("EXEMPLO: Análise de Drift de Configuração")
    print("=" * 70)
    
    # Configuração inicial (baseline) - Segura
    baseline_config = {
        "auth": {
            "require_mfa": True,
            "session_timeout": 3600,  # 1 hora
            "max_login_attempts": 5,
            "lockout_duration": 900,  # 15 minutos
        },
        "ssl": {
            "verify": True,
            "min_protocol": "TLSv1.2",
        },
        "cors": {
            "allowed_origins": ["https://app.example.com"],
        },
        "debug": {
            "enabled": False,
        },
    }
    
    # Configuração atual - Degradada
    current_config = {
        "auth": {
            "require_mfa": False,  # MFA desabilitado!
            "session_timeout": 86400,  # 24 horas (muito longo)
            "max_login_attempts": 10,  # Aumentado
            "lockout_duration": 300,  # Reduzido para 5 minutos
        },
        "ssl": {
            "verify": False,  # Verificação SSL desabilitada!
            "min_protocol": "TLSv1.0",  # Protocolo antigo e inseguro
        },
        "cors": {
            "allowed_origins": ["*"],  # Permissivo demais!
        },
        "debug": {
            "enabled": True,  # Debug habilitado em produção!
        },
    }
    
    # Analisar drift
    analyzer = ConfigDriftAnalyzer()
    
    baseline_date = datetime.now() - timedelta(days=90)
    current_date = datetime.now()
    
    print("\n📊 Analisando drift de configuração...")
    print(f"   Baseline: {baseline_date.strftime('%Y-%m-%d')}")
    print(f"   Atual: {current_date.strftime('%Y-%m-%d')}")
    print(f"   Período: {(current_date - baseline_date).days} dias\n")
    
    drift = analyzer.analyze_drift(
        baseline=baseline_config,
        current=current_config,
        baseline_date=baseline_date,
        current_date=current_date,
    )
    
    # Resultados
    print(f"⚠️  Score de Degradação: {drift.degradation_score:.1f}/100")
    print(f"   {drift.explanation}\n")
    
    print(f"🔍 Mudanças de Risco Detectadas: {len(drift.risk_changes)}\n")
    
    for i, change in enumerate(drift.risk_changes, 1):
        print(f"  {i}. {change['path']}")
        print(f"     Baseline: {change['baseline']}")
        print(f"     Atual:    {change['current']}")
        print(f"     Risco:    {change['risk_level'].upper()}\n")
    
    print("💡 Recomendações:")
    for rec in drift.recommendations:
        print(f"   • {rec}")
    
    print("\n" + "=" * 70)


def exemplo_drift_gradual():
    """Demonstra como drift acontece gradualmente."""
    
    print("\n" + "=" * 70)
    print("EXEMPLO: Drift Gradual ao Longo do Tempo")
    print("=" * 70)
    
    # Simulação de mudanças incrementais
    configs = [
        {
            "month": "Mês 1",
            "config": {
                "auth": {"require_mfa": True, "session_timeout": 3600},
                "ssl": {"verify": True},
                "debug": {"enabled": False},
            },
        },
        {
            "month": "Mês 2",
            "config": {
                "auth": {"require_mfa": True, "session_timeout": 7200},  # Timeout aumentado
                "ssl": {"verify": True},
                "debug": {"enabled": False},
            },
        },
        {
            "month": "Mês 3",
            "config": {
                "auth": {"require_mfa": False, "session_timeout": 7200},  # MFA desabilitado
                "ssl": {"verify": True},
                "debug": {"enabled": False},
            },
        },
        {
            "month": "Mês 4",
            "config": {
                "auth": {"require_mfa": False, "session_timeout": 86400},  # Timeout muito longo
                "ssl": {"verify": False},  # SSL verification desabilitada
                "debug": {"enabled": True},  # Debug habilitado
            },
        },
    ]
    
    analyzer = ConfigDriftAnalyzer()
    
    baseline = configs[0]["config"]
    
    print("\n📈 Trajetória de Degradação:\n")
    
    for i, snapshot in enumerate(configs[1:], 1):
        drift = analyzer.analyze_drift(
            baseline=baseline,
            current=snapshot["config"],
            baseline_date=datetime.now() - timedelta(days=90),
            current_date=datetime.now() - timedelta(days=90 - (i * 30)),
        )
        
        print(f"  {snapshot['month']}:")
        print(f"    Degradação: {drift.degradation_score:.1f}/100")
        print(f"    Mudanças de risco: {len(drift.risk_changes)}")
        print()
    
    print("=" * 70)
    print("\n💡 Lição: Drift de configuração acontece gradualmente.")
    print("   Mudanças individuais podem parecer inofensivas,")
    print("   mas a combinação cria um risco sistêmico.")


if __name__ == "__main__":
    exemplo_config_drift()
    exemplo_drift_gradual()
