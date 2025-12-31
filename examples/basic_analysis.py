"""
Exemplo Básico: Análise de Código para Sinais de Segurança

Este exemplo demonstra como usar o Security Signal Lab para analisar
código fonte e detectar pré-vulnerabilidades.
"""

from src.detectors.code_detector import CodeDetector
from src.explanation.explainer import RiskExplainer


def exemplo_codigo_inseguro():
    """Demonstra detecção de padrões inseguros em código."""
    
    print("=" * 70)
    print("EXEMPLO 1: Análise de Código com Padrões Inseguros")
    print("=" * 70)
    
    # Código com vários problemas de segurança
    codigo_inseguro = """
def authenticate_user(username, password):
    # PROBLEMA: Comparação direta de senha (hardcoded)
    if username == "admin" and password == "admin123":
        return True
    return False

def get_user_data(user_id):
    # PROBLEMA: SQL injection risk
    query = "SELECT * FROM users WHERE id = " + user_id
    return execute_query(query)

def load_config():
    # PROBLEMA: Uso de eval()
    config_str = read_file("config.py")
    return eval(config_str)

# PROBLEMA: Credenciais hardcoded
api_key = "sk_live_1234567890abcdef"
database_password = "super_secret_password_123"
"""
    
    # Inicializar detector
    detector = CodeDetector()
    
    # Detectar sinais
    print("\n🔍 Analisando código...")
    signals = detector.detect(codigo_inseguro, file_path="exemplo.py")
    
    print(f"\n✅ Detectados {len(signals)} sinais de segurança:\n")
    
    # Mostrar cada sinal com explicação
    explainer = RiskExplainer()
    
    for i, signal in enumerate(signals, 1):
        print(f"{'─' * 70}")
        print(f"SINAL {i}: {signal.title}")
        print(f"  Tipo: {signal.signal_type.value}")
        print(f"  Nível de Risco: {signal.risk_level.value.upper()}")
        print(f"  Score: {signal.risk_score}/100")
        print(f"  Linha: {signal.context.get('line', 'N/A')}")
        print(f"\n  📝 Descrição:")
        print(f"  {signal.description}")
        
        # Explicação detalhada
        explanation = explainer.explain(signal)
        print(f"\n  💡 Por que isso importa:")
        print(f"  {explanation['why_this_matters']}")
        
        print(f"\n  🔧 Passos de Mitigação:")
        for step in explanation['mitigation_steps'][:3]:  # Primeiros 3 passos
            print(f"    • {step}")
        
        print()
    
    print("=" * 70)


def exemplo_codigo_seguro():
    """Demonstra código seguro após correções."""
    
    print("\n" + "=" * 70)
    print("EXEMPLO 2: Versão Corrigida (Segura)")
    print("=" * 70)
    
    codigo_seguro = """
import os
import hashlib
from sqlalchemy import text

def authenticate_user(username, password):
    # CORRETO: Usa hash seguro
    stored_hash = get_user_password_hash(username)
    return hashlib.pbkdf2_hmac('sha256', password.encode(), b'salt', 100000) == stored_hash

def get_user_data(user_id):
    # CORRETO: Query parametrizada
    query = text("SELECT * FROM users WHERE id = :user_id")
    return execute_query(query, user_id=user_id)

def load_config():
    # CORRETO: Usa parser seguro
    import json
    config_str = read_file("config.json")
    return json.loads(config_str)

# CORRETO: Usa variável de ambiente
api_key = os.getenv("API_KEY")
database_password = os.getenv("DB_PASSWORD")
"""
    
    detector = CodeDetector()
    signals = detector.detect(codigo_seguro, file_path="exemplo_corrigido.py")
    
    if signals:
        print(f"\n⚠️  Ainda detectados {len(signals)} sinais menores")
        for signal in signals:
            print(f"  - {signal.title} (Score: {signal.risk_score})")
    else:
        print("\n✅ Nenhum sinal de risco detectado!")
        print("   O código segue práticas de segurança recomendadas.")
    
    print("=" * 70)


if __name__ == "__main__":
    exemplo_codigo_inseguro()
    exemplo_codigo_seguro()
