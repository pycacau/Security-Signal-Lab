# Sugestões de Commits Profissionais

Este documento contém sugestões de commits profissionais para o projeto Security Signal Lab. Todos os commits seguem o formato:

```
Implementa [O QUE FOI FEITO] para [QUAL PROBLEMA DE SEGURANÇA OU APRENDIZADO FOI RESOLVIDO]
```

## Commits Iniciais (Setup do Projeto)

### 1. Estrutura Base
```
Implementa estrutura base do projeto com arquitetura modular para análise educacional de sinais de segurança
```

### 2. Core Models
```
Implementa modelos de dados core com Pydantic para validação e serialização de sinais de segurança
```

### 3. Detectors
```
Implementa sistema de detecção modular com CodeDetector para identificar pré-vulnerabilidades em código fonte
```

```
Implementa ConfigDetector para análise de configurações inseguras e detecção de padrões de risco
```

```
Implementa BehaviorDetector para análise comportamental e detecção de anomalias de segurança
```

### 4. Analyzers
```
Implementa ConfigDriftAnalyzer para detectar degradação progressiva de segurança em configurações
```

```
Implementa TemporalAnalyzer para análise de padrões temporais e identificação de tendências de risco
```

```
Implementa PatternAnalyzer para identificar padrões recorrentes e correlações entre sinais de segurança
```

### 5. Correlator
```
Implementa motor de correlação de riscos para identificar degradação progressiva de segurança
```

```
Implementa RiskPathTracker para visualizar caminho entre configuração segura e estado de risco
```

### 6. Explanation Engine
```
Implementa motor de explicação educacional para gerar contexto e learning paths de sinais detectados
```

```
Implementa sistema de scoring de risco explicável com breakdown detalhado por nível de criticidade
```

```
Implementa gerador de learning paths personalizados baseado em padrões de segurança detectados
```

### 7. API
```
Implementa API REST com FastAPI para análise de código, configurações e comportamento
```

```
Implementa endpoints educacionais para explicação detalhada e geração de learning paths
```

```
Implementa documentação automática da API com Swagger e ReDoc para facilitar uso educacional
```

### 8. Exemplos
```
Adiciona exemplos práticos de análise de código para demonstrar detecção de pré-vulnerabilidades
```

```
Adiciona exemplo de análise de drift de configuração para ensino de degradação progressiva
```

```
Adiciona exemplo de correlação de riscos para demonstrar trajetórias temporais de vulnerabilidade
```

### 9. Documentação
```
Adiciona README profissional explicando conceitos de pré-vulnerabilidades e análise defensiva
```

```
Documenta arquitetura modular do sistema para facilitar extensão e manutenção educacional
```

```
Adiciona guia de contribuição com foco em qualidade e padrões profissionais de código
```

### 10. Infraestrutura
```
Implementa Dockerfile e docker-compose para facilitar deployment e ambiente de desenvolvimento
```

```
Configura ambiente de testes com pytest para garantir qualidade e confiabilidade do código
```

## Commits Futuros (Exemplos de Evolução)

### Features
```
Implementa integração com Git para análise de histórico de commits e rastreamento de degradação temporal
```

```
Adiciona modelo de ML para detecção mais precisa de padrões complexos de pré-vulnerabilidades
```

```
Implementa dashboard web interativo para visualização educacional de sinais e trajetórias de risco
```

```
Adiciona suporte para análise de infraestrutura como código para detecção de configurações inseguras
```

### Melhorias
```
Melhora precisão de CodeDetector com detecção de padrões avançados de SQL injection
```

```
Otimiza performance de análise temporal para processamento de grandes volumes de sinais históricos
```

```
Aprimora explicações educacionais com referências específicas a CVEs e vulnerabilidades conhecidas
```

```
Implementa sistema de alertas configuráveis para notificação de degradação crítica de segurança
```

### Correções
```
Corrige cálculo de score de degradação para refletir criticidade real de mudanças de configuração
```

```
Resolve problema de detecção de padrões em código com comentários e strings multi-linha
```

```
Corrige normalização de trajetórias de risco para melhor visualização temporal
```

## Padrão para Commits Específicos

### Para Detectors:
```
Implementa detecção de [PADRÃO] para identificar [PROBLEMA DE SEGURANÇA] antes que se torne vulnerabilidade explorável
```

Exemplos:
- `Implementa detecção de hardcoded credentials para identificar vazamento potencial de credenciais antes de comprometimento`
- `Implementa detecção de SQL injection patterns para prevenir vulnerabilidades de injeção de código`

### Para Analyzers:
```
Implementa análise de [TIPO] para [OBJETIVO EDUCACIONAL] e [PROBLEMA RESOLVIDO]
```

Exemplos:
- `Implementa análise de drift temporal para ensinar como configurações degradam progressivamente`
- `Implementa correlação de padrões para identificar como múltiplos sinais criam vulnerabilidades sistêmicas`

### Para Features Educacionais:
```
Adiciona [FEATURE] para [MELHORAR APRENDIZADO] sobre [CONCEITO DE SEGURANÇA]
```

Exemplos:
- `Adiciona explicações detalhadas de timing attacks para ensinar vulnerabilidades de autenticação`
- `Implementa visualização de caminho de risco para demonstrar como sistemas evoluem para vulnerabilidades`

## Boas Práticas

1. **Seja Específico**: Nomeie exatamente o que foi implementado
2. **Mencione o Problema**: Explique qual problema de segurança ou aprendizado foi resolvido
3. **Foque no Valor**: Destaque o valor educacional ou de segurança
4. **Use Verbos de Ação**: "Implementa", "Adiciona", "Corrige", "Melhora"
5. **Evite Genéricos**: Nunca use "update", "fix", "initial commit"

## Exemplos a Evitar

❌ `initial commit`  
❌ `update code`  
❌ `fix bug`  
❌ `add stuff`  
❌ `changes`  

## Exemplos Corretos

✅ `Implementa motor de correlação de riscos para identificar degradação progressiva de segurança`  
✅ `Adiciona detector de configurações inseguras para prevenir vulnerabilidades de SSL e CORS`  
✅ `Corrige cálculo de score de risco para refletir criticidade real de sinais detectados`
