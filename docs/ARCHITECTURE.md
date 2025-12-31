# Arquitetura do Security Signal Lab

## Visão Geral

O Security Signal Lab é construído com uma arquitetura modular focada em extensibilidade, manutenibilidade e clareza educacional.

## Componentes Principais

### 1. Core Module (`src/core/`)

**Responsabilidade**: Modelos de dados, configuração e infraestrutura base.

#### Componentes:
- **models.py**: Modelos Pydantic para validação e serialização
- **config.py**: Configurações da aplicação
- **database.py**: Setup do banco de dados (SQLAlchemy)

### 2. Detectors Module (`src/detectors/`)

**Responsabilidade**: Detecção de sinais de segurança.

#### Detectors:
- **CodeDetector**: Análise de código fonte
- **ConfigDetector**: Análise de configurações
- **BehaviorDetector**: Análise comportamental

#### Padrão Base:
Todos os detectors herdam de `BaseDetector` que define a interface comum:
```python
class BaseDetector(ABC):
    @abstractmethod
    def detect(source, **kwargs) -> List[SecuritySignal]
    @abstractmethod
    def get_supported_patterns() -> List[str]
```

### 3. Analyzers Module (`src/analyzers/`)

**Responsabilidade**: Análise avançada de sinais e padrões.

#### Analyzers:
- **ConfigDriftAnalyzer**: Detecta degradação de configuração
- **TemporalAnalyzer**: Análise temporal de padrões
- **PatternAnalyzer**: Identificação de padrões recorrentes

### 4. Correlator Module (`src/correlator/`)

**Responsabilidade**: Correlação de riscos e rastreamento de trajetórias.

#### Componentes:
- **RiskCorrelator**: Correlaciona riscos de múltiplas fontes
- **RiskPathTracker**: Rastreia caminhos de risco ao longo do tempo

### 5. Explanation Module (`src/explanation/`)

**Responsabilidade**: Geração de explicações educacionais.

#### Componentes:
- **RiskExplainer**: Gera explicações detalhadas
- **RiskScorer**: Calcula scores de risco
- **LearningPathGenerator**: Cria caminhos de aprendizado personalizados

### 6. API Module (`src/api/`)

**Responsabilidade**: Interface REST para acesso aos recursos.

#### Rotas:
- `/api/v1/analysis`: Análise de código/config/comportamento
- `/api/v1/signals`: Análise de sinais (drift, temporal, padrões)
- `/api/v1/education`: Recursos educacionais

## Fluxo de Dados

```
Input (Code/Config/Behavior)
    ↓
Detector (CodeDetector/ConfigDetector/BehaviorDetector)
    ↓
SecuritySignal(s)
    ↓
Analyzer (Drift/Temporal/Pattern)
    ↓
RiskCorrelation / RiskPath
    ↓
Explanation Engine
    ↓
Educational Response (com explicações, learning paths, etc.)
```

## Design Patterns

### 1. Strategy Pattern
Detectors implementam a mesma interface mas com estratégias diferentes de detecção.

### 2. Factory Pattern
Pode ser usado para criar detectors baseado no tipo de fonte.

### 3. Chain of Responsibility
Analyzer pode ser encadeado para análises múltiplas.

## Extensibilidade

### Adicionar Novo Detector

1. Criar classe herdando de `BaseDetector`
2. Implementar `detect()` e `get_supported_patterns()`
3. Registrar no módulo `detectors/__init__.py`

### Adicionar Novo Analyzer

1. Criar classe no módulo `analyzers/`
2. Implementar métodos de análise específicos
3. Integrar com API routes se necessário

## Escalabilidade

### Banco de Dados
- SQLite para desenvolvimento
- PostgreSQL para produção (configurável via `database_url`)

### Performance
- Processamento assíncrono via FastAPI
- Cache de resultados quando apropriado
- Processamento em lote para múltiplas análises

## Segurança da Aplicação

### Princípios Aplicados:
1. **Input Validation**: Pydantic valida todos os inputs
2. **No Code Execution**: Nunca executa código fornecido
3. **Read-Only Analysis**: Apenas análise, sem modificações
4. **Rate Limiting**: (a ser implementado) Limite de requisições

## Testing Strategy

### Testes Unitários
- Cada detector, analyzer e componente isolado

### Testes de Integração
- Fluxo completo de análise
- API endpoints

### Testes Educacionais
- Cenários de aprendizado
- Exemplos práticos

## Futuras Melhorias

1. **ML Models**: Modelos treinados para detecção mais precisa
2. **Git Integration**: Análise de histórico de commits
3. **CI/CD Integration**: Plugin para pipelines
4. **Dashboard Web**: Interface visual interativa
5. **Collaborative Features**: Compartilhamento de análises

## Decisões de Arquitetura

### Por que FastAPI?
- Auto-documentação (Swagger/OpenAPI)
- Performance (async nativo)
- Type hints e validação (Pydantic)

### Por que Pydantic?
- Validação automática
- Serialização/deserialização
- Type safety

### Por que SQLAlchemy?
- ORM flexível
- Suporte a múltiplos bancos
- Migrations com Alembic

### Por que Modular?
- Facilita testes
- Permite extensão
- Clareza de responsabilidades
- Reutilização de código
