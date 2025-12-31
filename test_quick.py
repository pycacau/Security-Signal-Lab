"""Teste rápido do Security Signal Lab."""

import sys

def test_imports():
    """Testa se todos os imports funcionam."""
    print("=" * 70)
    print("TESTE DE IMPORTS")
    print("=" * 70)
    
    try:
        from src.detectors import CodeDetector, ConfigDetector, BehaviorDetector
        print("[OK] Detectors importados com sucesso")
    except Exception as e:
        print(f"[ERRO] Erro ao importar detectors: {e}")
        return False
    
    try:
        from src.analyzers import ConfigDriftAnalyzer, TemporalAnalyzer
        print("[OK] Analyzers importados com sucesso")
    except Exception as e:
        print(f"[ERRO] Erro ao importar analyzers: {e}")
        return False
    
    try:
        from src.correlator import RiskCorrelator, RiskPathTracker
        print("[OK] Correlators importados com sucesso")
    except Exception as e:
        print(f"[ERRO] Erro ao importar correlators: {e}")
        return False
    
    try:
        from src.explanation import RiskExplainer, RiskScorer
        print("[OK] Explanation engine importado com sucesso")
    except Exception as e:
        print(f"[ERRO] Erro ao importar explanation: {e}")
        return False
    
    return True


def test_code_detector():
    """Testa CodeDetector."""
    print("\n" + "=" * 70)
    print("TESTE: CodeDetector")
    print("=" * 70)
    
    try:
        from src.detectors import CodeDetector
        
        detector = CodeDetector()
        print(f"[OK] CodeDetector criado")
        print(f"  Padroes suportados: {len(detector.get_supported_patterns())}")
        
        # Teste com codigo inseguro
        code = '''
def login(username, password):
    if username == "admin" and password == "admin123":
        return True
    password = "hardcoded123"
    return False
'''
        signals = detector.detect(code, file_path="test.py")
        print(f"[OK] Analise concluida: {len(signals)} sinais detectados")
        
        for signal in signals:
            print(f"  - {signal.title} (Risco: {signal.risk_score}/100)")
        
        return True
    except Exception as e:
        print(f"[ERRO] Erro: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_config_detector():
    """Testa ConfigDetector."""
    print("\n" + "=" * 70)
    print("TESTE: ConfigDetector")
    print("=" * 70)
    
    try:
        from src.detectors import ConfigDetector
        
        detector = ConfigDetector()
        print("[OK] ConfigDetector criado")
        
        # Teste com configuracao insegura
        config = {
            "ssl": {"verify": False},
            "cors": {"allowed_origins": ["*"]},
            "debug": {"enabled": True}
        }
        
        signals = detector.detect(config, config_path="config.yaml")
        print(f"[OK] Analise concluida: {len(signals)} sinais detectados")
        
        for signal in signals:
            print(f"  - {signal.title} (Risco: {signal.risk_score}/100)")
        
        return True
    except Exception as e:
        print(f"[ERRO] Erro: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_drift_analyzer():
    """Testa ConfigDriftAnalyzer."""
    print("\n" + "=" * 70)
    print("TESTE: ConfigDriftAnalyzer")
    print("=" * 70)
    
    try:
        from src.analyzers import ConfigDriftAnalyzer
        from datetime import datetime, timedelta
        
        analyzer = ConfigDriftAnalyzer()
        print("[OK] ConfigDriftAnalyzer criado")
        
        baseline = {
            "auth": {"require_mfa": True, "session_timeout": 3600},
            "ssl": {"verify": True}
        }
        
        current = {
            "auth": {"require_mfa": False, "session_timeout": 86400},
            "ssl": {"verify": False}
        }
        
        drift = analyzer.analyze_drift(
            baseline,
            current,
            baseline_date=datetime.now() - timedelta(days=30),
            current_date=datetime.now()
        )
        
        print(f"[OK] Analise de drift concluida")
        print(f"  Score de degradacao: {drift.degradation_score:.1f}/100")
        print(f"  Mudancas de risco: {len(drift.risk_changes)}")
        
        return True
    except Exception as e:
        print(f"[ERRO] Erro: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Executa todos os testes."""
    print("\nSECURITY SIGNAL LAB - TESTE RAPIDO\n")
    
    results = []
    
    results.append(("Imports", test_imports()))
    results.append(("CodeDetector", test_code_detector()))
    results.append(("ConfigDetector", test_config_detector()))
    results.append(("DriftAnalyzer", test_drift_analyzer()))
    
    # Resumo
    print("\n" + "=" * 70)
    print("RESUMO DOS TESTES")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "[OK] PASSOU" if result else "[ERRO] FALHOU"
        print(f"  {name}: {status}")
    
    print(f"\n  Total: {passed}/{total} testes passaram")
    
    if passed == total:
        print("\n[OK] Todos os testes passaram! O projeto esta funcionando corretamente.")
        return 0
    else:
        print(f"\n[ERRO] {total - passed} teste(s) falharam. Verifique os erros acima.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
