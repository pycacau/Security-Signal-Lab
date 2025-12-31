# Quick Start Guide

Guia rápido para começar a usar o Security Signal Lab.

## Instalação Rápida

```bash
# 1. Clone o repositório
git clone https://github.com/pycacau/Security-Signal-Lab.git
cd Security-Signal-Lab

# 2. Crie ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# 3. Instale dependências
pip install -r requirements.txt

# 4. Execute a aplicação
uvicorn src.main:app --reload
```

A API estará disponível em `http://localhost:8000`

## Uso Básico

### 1. Analisar Código

```python
from src.detectors.code_detector import CodeDetector

detector = CodeDetector()
code = '''
def login(username, password):
    if username == "admin" and password == "admin123":
        return True
'''

signals = detector.detect(code)
for signal in signals:
    print(f"{signal.title}: {signal.risk_score}/100")
```

### 2. Analisar Configuração

```python
from src.detectors.config_detector import ConfigDetector

detector = ConfigDetector()
config = {
    "ssl": {"verify": False},
    "cors": {"allowed_origins": ["*"]}
}

signals = detector.detect(config)
for signal in signals:
    print(f"{signal.title}")
```

### 3. Análise de Drift

```python
from src.analyzers.drift_analyzer import ConfigDriftAnalyzer

analyzer = ConfigDriftAnalyzer()
baseline = {"auth": {"require_mfa": True}}
current = {"auth": {"require_mfa": False}}

drift = analyzer.analyze_drift(baseline, current)
print(f"Degradação: {drift.degradation_score}/100")
```

### 4. Usar API REST

```bash
# Analisar código
curl -X POST "http://localhost:8000/api/v1/analysis/" \
  -H "Content-Type: application/json" \
  -d '{
    "source_type": "code",
    "content": "password = \"admin123\""
  }'
```

## Documentação Interativa

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Próximos Passos

1. Explore os exemplos em `examples/`
2. Leia os cenários educacionais em `examples/learning_scenarios/`
3. Consulte a documentação em `docs/`
4. Experimente com seu próprio código!

## Comandos Úteis

```bash
# Rodar testes
pytest

# Formatar código
black src/

# Verificar lint
flake8 src/

# Rodar com Docker
docker-compose up
```

## Suporte

Para dúvidas ou problemas:
1. Consulte a documentação em `docs/`
2. Veja exemplos em `examples/`
3. Abra uma issue no GitHub
