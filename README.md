# 🔒 Security Signal Lab

> **Plataforma educacional avançada para detecção proativa de sinais de risco em sistemas de software**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)

## 🎯 Visão Geral

O **Security Signal Lab** é uma plataforma educacional inovadora que identifica, classifica e explica sinais iniciais de risco em sistemas de software **antes** que esses riscos se tornem vulnerabilidades exploráveis. Este projeto representa uma abordagem defensiva e preventiva à segurança de software, focada em educação e melhoria contínua.

### Por que este projeto existe?

Em um mundo onde vulnerabilidades são descobertas apenas após serem exploradas, o Security Signal Lab adota uma abordagem diferente: **detectar padrões de risco emergentes** que, se não tratados, evoluem para vulnerabilidades reais. Isso permite que desenvolvedores e equipes de segurança aprendam e corrijam problemas em estágios muito anteriores.

### 🚫 O que este projeto NÃO é

- ❌ **Não** executa testes de penetração tradicionais
- ❌ **Não** explora falhas de segurança
- ❌ **Não** cria malware, trojans ou ferramentas ofensivas
- ❌ **Não** automatiza ataques

### ✅ O que este projeto FAZ

- ✅ **Identifica pré-vulnerabilidades**: Má práticas repetidas que ainda não são CVEs, mas que seguem padrões de risco
- ✅ **Analisa drift de configuração**: Monitora como a segurança de um sistema degrada ao longo do tempo
- ✅ **Correlaciona riscos**: Conecta decisões humanas (commits, configurações) com risco técnico
- ✅ **Classificação explicável**: Não apenas um score, mas explicações claras de **por que** algo é arriscado
- ✅ **Visualização educacional**: Mostra visualmente como um sistema caminha em direção ao risco
- ✅ **Modo estudo**: Explicações detalhadas para aprendizado contínuo

---

## 🏗️ Arquitetura

### Stack Tecnológica

| Componente | Tecnologia | Justificativa |
|------------|-----------|---------------|
| **Backend** | Python 3.10+ | Linguagem padrão para segurança, análise de dados e ML |
| **API** | FastAPI | Framework moderno, auto-documentado, alto desempenho |
| **Machine Learning** | scikit-learn, pandas | Bibliotecas maduras para detecção de padrões |
| **Banco de Dados** | SQLite (dev) / PostgreSQL (prod) | Inicialmente simples, escalável para produção |
| **Validação** | Pydantic | Validação de dados robusta e type-safe |
| **Testes** | pytest | Framework de testes padrão da indústria |
| **Containerização** | Docker | Isolamento e portabilidade |

### Componentes Principais

```
┌─────────────────────────────────────────────────────────────┐
│                    Security Signal Lab                       │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Detectors  │  │   Analyzers  │  │  Correlator  │      │
│  │              │  │              │  │              │      │
│  │ - Code       │  │ - Config     │  │ - Risk       │      │
│  │ - Config     │  │   Drift      │  │   Path       │      │
│  │ - Behavior   │  │ - Temporal   │  │ - Decision   │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
│         │                  │                  │              │
│         └──────────────────┼──────────────────┘              │
│                            │                                 │
│                   ┌────────▼────────┐                        │
│                   │  Explanation    │                        │
│                   │     Engine      │                        │
│                   │                 │                        │
│                   │ - Risk Scoring  │                        │
│                   │ - Context       │                        │
│                   │ - Learning Path │                        │
│                   └────────┬────────┘                        │
│                            │                                 │
│                   ┌────────▼────────┐                        │
│                   │  FastAPI Layer  │                        │
│                   │                 │                        │
│                   │ - REST API      │                        │
│                   │ - Documentation │                        │
│                   │ - WebSocket     │                        │
│                   └─────────────────┘                        │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 📁 Estrutura do Projeto

```
security-signal-lab/
├── README.md                 # Este arquivo
├── LICENSE                   # Licença MIT
├── requirements.txt          # Dependências Python
├── .gitignore               # Arquivos ignorados pelo Git
├── docker-compose.yml       # Orquestração de containers
├── Dockerfile               # Container da aplicação
│
├── src/                     # Código fonte principal
│   ├── __init__.py
│   ├── main.py              # Ponto de entrada FastAPI
│   │
│   ├── core/                # Módulo core
│   │   ├── __init__.py
│   │   ├── models.py        # Modelos de dados (Pydantic)
│   │   ├── database.py      # Configuração do banco
│   │   └── config.py        # Configurações da aplicação
│   │
│   ├── detectors/           # Módulo de detecção
│   │   ├── __init__.py
│   │   ├── base.py          # Classe base para detectors
│   │   ├── code_detector.py      # Detecção em código
│   │   ├── config_detector.py    # Detecção em configurações
│   │   └── behavior_detector.py  # Detecção comportamental
│   │
│   ├── analyzers/           # Módulo de análise
│   │   ├── __init__.py
│   │   ├── drift_analyzer.py     # Análise de drift
│   │   ├── temporal_analyzer.py  # Análise temporal
│   │   └── pattern_analyzer.py   # Análise de padrões
│   │
│   ├── correlator/          # Motor de correlação
│   │   ├── __init__.py
│   │   ├── risk_correlator.py    # Correlação de riscos
│   │   └── path_tracker.py       # Rastreamento de caminhos
│   │
│   ├── explanation/         # Motor de explicação
│   │   ├── __init__.py
│   │   ├── explainer.py          # Geração de explicações
│   │   ├── risk_scorer.py        # Cálculo de scores
│   │   └── learning_path.py      # Caminhos de aprendizado
│   │
│   └── api/                 # Camada API
│       ├── __init__.py
│       ├── routes/          # Rotas da API
│       │   ├── __init__.py
│       │   ├── analysis.py
│       │   ├── signals.py
│       │   └── education.py
│       └── middleware.py    # Middlewares customizados
│
├── examples/                # Exemplos educacionais
│   ├── basic_analysis.py
│   ├── config_drift.py
│   ├── risk_correlation.py
│   └── learning_scenarios/
│       ├── scenario_1_weak_auth.md
│       ├── scenario_2_insecure_config.md
│       └── scenario_3_code_smell.md
│
├── tests/                   # Testes unitários e de integração
│   ├── __init__.py
│   ├── test_detectors.py
│   ├── test_analyzers.py
│   └── test_correlator.py
│
├── docs/                    # Documentação adicional
│   ├── ARCHITECTURE.md      # Arquitetura detalhada
│   ├── API.md               # Documentação da API
│   ├── DETECTORS.md         # Guia de detectors
│   └── CONTRIBUTING.md      # Guia de contribuição
│
└── data/                    # Dados de exemplo (não versionado)
    ├── samples/             # Amostras para análise
    └── models/              # Modelos ML treinados (opcional)
```

---

## 🚀 Começando

### Pré-requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)
- Docker e Docker Compose (opcional, para containerização)

### Instalação

1. **Clone o repositório:**

```bash
git clone https://github.com/pycacau/Security-Signal-Lab.git
cd Security-Signal-Lab
```

2. **Crie um ambiente virtual:**

```bash
python -m venv venv

# No Windows
venv\Scripts\activate

# No Linux/Mac
source venv/bin/activate
```

3. **Instale as dependências:**

```bash
pip install -r requirements.txt
```

4. **Inicialize o banco de dados:**

```bash
python -m src.core.database init
```

5. **Execute a aplicação:**

```bash
uvicorn src.main:app --reload
```

A API estará disponível em `http://localhost:8000`

### Documentação Interativa

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Usando Docker

```bash
docker-compose up -d
```

---

## 📚 Exemplos de Uso

### Exemplo 1: Analisando Código para Pré-vulnerabilidades

```python
from src.detectors.code_detector import CodeDetector
from src.explanation.explainer import RiskExplainer

# Inicializar detector
detector = CodeDetector()

# Analisar código
code_sample = """
def authenticate_user(username, password):
    if username == "admin" and password == "admin123":
        return True
    return False
"""

signals = detector.detect(code_sample)

# Obter explicação educacional
explainer = RiskExplainer()
explanation = explainer.explain(signals[0])

print(f"Risco detectado: {explanation.risk_level}")
print(f"Explicação: {explanation.description}")
print(f"Caminho de aprendizado: {explanation.learning_path}")
```

### Exemplo 2: Monitorando Drift de Configuração

```python
from src.analyzers.drift_analyzer import ConfigDriftAnalyzer

analyzer = ConfigDriftAnalyzer()

# Configuração inicial (baseline)
baseline = {"auth": {"require_mfa": True, "session_timeout": 3600}}

# Configuração atual
current = {"auth": {"require_mfa": False, "session_timeout": 86400}}

drift = analyzer.analyze_drift(baseline, current)

print(f"Degradação detectada: {drift.degradation_score}")
print(f"Mudanças arriscadas: {drift.risk_changes}")
```

### Exemplo 3: Correlação de Riscos

```python
from src.correlator.risk_correlator import RiskCorrelator

correlator = RiskCorrelator()

# Dados históricos
historical_data = {
    "commits": [...],
    "config_changes": [...],
    "code_signals": [...]
}

correlation = correlator.correlate(historical_data)

print(f"Padrão identificado: {correlation.pattern}")
print(f"Trajetória de risco: {correlation.risk_trajectory}")
```

---

## 🧠 Conceitos Educacionais

### Pré-vulnerabilidade

Uma **pré-vulnerabilidade** é um padrão de código, configuração ou comportamento que:
- Ainda não foi explorado como CVE
- Segue padrões conhecidos de vulnerabilidades
- Pode evoluir para uma vulnerabilidade real se não tratada
- Indica uma compreensão incompleta de segurança

**Exemplo**: Hardcoded credentials que não estão expostas, mas seguem o mesmo padrão de vulnerabilidades conhecidas.

### Drift de Configuração

**Drift de configuração** ocorre quando configurações de segurança degradam gradualmente ao longo do tempo, muitas vezes devido a:
- Deployments rápidos
- Pressão por features
- Falta de revisão de configuração
- Mudanças incrementais que parecem inofensivas individualmente

### Caminho de Risco

Um **caminho de risco** é uma sequência temporal de decisões ou mudanças que levam um sistema de um estado seguro para um estado arriscado. Este conceito ajuda a entender:
- Como vulnerabilidades emergem progressivamente
- O ponto exato onde intervenção seria mais efetiva
- Correlação entre decisões humanas e risco técnico

---

## 🎓 Casos de Uso Educacionais

O projeto inclui cenários de aprendizado que demonstram:

1. **Como código inseguro evolui**: Sequências de commits mostrando degradação gradual
2. **Impacto de configurações**: Como mudanças aparentemente pequenas criam riscos sistêmicos
3. **Correlação temporal**: Como eventos aparentemente não relacionados criam vulnerabilidades
4. **Explicabilidade**: Por que algo é arriscado, não apenas que é arriscado

---

## 🔬 Metodologia de Detecção

### Análise de Padrões

Utilizamos Machine Learning para identificar padrões que:
- Correlacionam com vulnerabilidades históricas
- Indicam degradação de segurança
- Preveem trajetórias de risco

### Explicabilidade

Cada sinal detectado inclui:
- **Score de risco** (0-100)
- **Descrição clara** do problema
- **Contexto** de por que é arriscado
- **Referências** a vulnerabilidades similares conhecidas
- **Caminho de aprendizado** recomendado

---

## 🛡️ Ética e Uso Responsável

Este projeto foi desenvolvido com os seguintes princípios:

- ✅ **Foco defensivo**: Apenas detecção e educação
- ✅ **Transparência**: Código aberto e explicável
- ✅ **Responsabilidade**: Uso apenas em sistemas próprios ou autorizados
- ✅ **Educação**: Prioriza aprendizado sobre demonstração de falhas

---

## 📊 Roadmap

### Versão 1.0 (Atual)
- [x] Core engine de detecção
- [x] Análise de código e configurações
- [x] Motor de correlação básico
- [x] API REST completa
- [x] Sistema de explicação educacional

### Versão 1.1 (Próxima)
- [ ] Dashboard web interativo
- [ ] Integração com Git para análise de histórico
- [ ] Modelos ML pré-treinados
- [ ] Exportação de relatórios educacionais

### Versão 2.0 (Futuro)
- [ ] Análise de infraestrutura como código
- [ ] Integração com CI/CD
- [ ] Marketplace de detectors customizados
- [ ] Certificações educacionais

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor, leia [CONTRIBUTING.md](docs/CONTRIBUTING.md) para detalhes sobre nosso código de conduta e processo de submissão de pull requests.

---

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

---

## 👤 Autor

**pycacau**

- GitHub: [@pycacau](https://github.com/pycacau)
- Projeto: [Security Signal Lab](https://github.com/pycacau/Security-Signal-Lab)

---

## 🙏 Agradecimentos

- Comunidade de segurança defensiva
- Pesquisadores em explicabilidade de ML
- Educadores em cibersegurança

---

## 📧 Contato

Para questões, sugestões ou colaborações, abra uma [issue](https://github.com/pycacau/Security-Signal-Lab/issues) no repositório.

---

<div align="center">

**Desenvolvido com ❤️ para educação em segurança defensiva**

*"Prevenir é melhor que remediar. Educar é melhor que corrigir."*

</div>
