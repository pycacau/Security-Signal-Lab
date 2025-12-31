# Cenário Educacional 2: Configuração Insegura

## Contexto

Uma aplicação web que inicialmente tinha configurações seguras, mas ao longo do tempo, várias mudanças degradaram a segurança. Este cenário demonstra o conceito de "drift de configuração".

## Timeline de Degradação

### Mês 1: Configuração Inicial (Segura)

```yaml
auth:
  require_mfa: true
  session_timeout: 3600  # 1 hora
  max_login_attempts: 5

ssl:
  verify: true
  min_protocol: "TLSv1.2"

cors:
  allowed_origins:
    - "https://app.example.com"

debug:
  enabled: false
```

### Mês 2: Primeira Mudança (Baixo Risco)

**Mudança**: Aumento do timeout de sessão para melhorar UX

```yaml
auth:
  session_timeout: 7200  # 2 horas (aumentado)
```

**Justificativa**: "Usuários reclamaram de logout frequente"

### Mês 3: Segunda Mudança (Médio Risco)

**Mudança**: MFA desabilitado temporariamente

```yaml
auth:
  require_mfa: false  # Desabilitado!
```

**Justificativa**: "Alguns usuários estão tendo problemas, vamos desabilitar temporariamente"

### Mês 4: Terceira Mudança (Alto Risco)

**Mudança**: CORS permissivo e SSL verification desabilitada

```yaml
ssl:
  verify: false  # Verificação desabilitada!

cors:
  allowed_origins: ["*"]  # Muito permissivo!
```

**Justificativa**: "Precisamos integrar com outro sistema rapidamente"

### Mês 5: Problema Crítico

**Resultado**: Sistema com múltiplas vulnerabilidades
- Sem MFA
- Sessões muito longas
- SSL não verificado
- CORS totalmente aberto

## Análise do Drift

### Score de Degradação: 85/100

### Mudanças de Risco Identificadas:

1. **auth.require_mfa**: `true` → `false` (RISCO ALTO)
2. **auth.session_timeout**: `3600` → `86400` (RISCO MÉDIO)
3. **ssl.verify**: `true` → `false` (RISCO CRÍTICO)
4. **cors.allowed_origins**: `["https://app.example.com"]` → `["*"]` (RISCO ALTO)

## Por que isso acontece?

1. **Pressão por Features**: Deploy rápido sem revisão de segurança
2. **"Temporário" vira Permanente**: Mudanças temporárias nunca são revertidas
3. **Falta de Revisão**: Ninguém revisa mudanças de configuração
4. **Falta de Baseline**: Não há referência do que é seguro

## Como Prevenir?

### 1. Baseline de Configuração Segura

```python
SECURE_BASELINE = {
    "auth": {
        "require_mfa": True,
        "session_timeout": 3600,
        "max_login_attempts": 5,
    },
    "ssl": {
        "verify": True,
        "min_protocol": "TLSv1.2",
    },
    # ... outras configurações
}
```

### 2. Validação Automática

```python
def validate_config(config):
    """Valida configuração contra baseline."""
    violations = []
    
    if not config.get("auth", {}).get("require_mfa"):
        violations.append("MFA is required and cannot be disabled")
    
    if config.get("ssl", {}).get("verify") == False:
        violations.append("SSL verification cannot be disabled")
    
    if "*" in config.get("cors", {}).get("allowed_origins", []):
        violations.append("Wildcard CORS is not allowed")
    
    return violations
```

### 3. Revisão Obrigatória

- Todas as mudanças de configuração requerem aprovação
- Revisão por pares focada em segurança
- Testes automatizados de configuração

### 4. Monitoramento Contínuo

```python
from src.analyzers.drift_analyzer import ConfigDriftAnalyzer

# Executar periodicamente
analyzer = ConfigDriftAnalyzer()
drift = analyzer.analyze_drift(baseline_config, current_config)

if drift.degradation_score > 50:
    alert_security_team(drift)
```

## Lições Aprendidas

1. **Configuração é Código**: Trate configurações com o mesmo rigor
2. **Drift é Inevitável**: Sem controle, configurações degradam
3. **Detecção Automática**: Ferramentas podem detectar drift antes que seja problema
4. **Baseline Essencial**: Sem baseline, não há referência do que é seguro
5. **Revisão Contínua**: Revisar configurações regularmente

## Exercícios

1. Crie um baseline de configuração segura para sua stack
2. Implemente validação automática de configuração
3. Configure alertas para mudanças de segurança
4. Crie processo de revisão de configuração
5. Automatize análise de drift

## Referências

- [OWASP Secure Configuration Guide](https://owasp.org/www-project-secure-headers/)
- [NIST Configuration Management](https://csrc.nist.gov/publications/detail/sp/800-128/final)
- [12 Factor App - Configuration](https://12factor.net/config)
