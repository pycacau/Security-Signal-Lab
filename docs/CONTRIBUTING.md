# Guia de Contribuição

Obrigado por considerar contribuir com o Security Signal Lab!

## Código de Conduta

Este projeto segue princípios de:
- Respeito mútuo
- Foco educacional
- Segurança defensiva
- Transparência

## Como Contribuir

### 1. Reportar Issues

Ao reportar um issue:
- Use um título descritivo
- Descreva o problema claramente
- Inclua passos para reproduzir
- Especifique versão e ambiente

### 2. Sugerir Melhorias

Sugestões são bem-vindas! Para features:
- Abra uma issue descrevendo a ideia
- Explique o valor educacional
- Discuta implementação se tiver ideias

### 3. Submeter Pull Requests

#### Processo:

1. **Fork o repositório**

2. **Crie uma branch**
   ```bash
   git checkout -b feature/nova-funcionalidade
   ```

3. **Siga os padrões de código**
   - Use `black` para formatação
   - Use type hints
   - Documente funções públicas
   - Siga PEP 8

4. **Escreva testes**
   - Testes unitários para nova funcionalidade
   - Testes de integração se aplicável

5. **Atualize documentação**
   - README se necessário
   - Docstrings em código novo
   - Exemplos se aplicável

6. **Commits descritivos**
   - Use commits descritivos e profissionais
   - Formato: "Implementa [O QUE] para [PROBLEMA]"

7. **Submeta o PR**
   - Descreva mudanças claramente
   - Referencie issues relacionadas

## Padrões de Código

### Formatação
```bash
black src/
flake8 src/
mypy src/
```

### Type Hints
Sempre use type hints em funções públicas:
```python
def detect(source: str, file_path: str | None = None) -> List[SecuritySignal]:
    ...
```

### Docstrings
Use docstrings Google style:
```python
def analyze_drift(
    self,
    baseline: Dict[str, Any],
    current: Dict[str, Any],
) -> DriftAnalysis:
    """
    Analyze drift between baseline and current configurations.
    
    Args:
        baseline: Baseline configuration snapshot
        current: Current configuration snapshot
    
    Returns:
        DriftAnalysis object with degradation metrics
    """
```

## Testes

### Rodar Testes
```bash
pytest
pytest --cov=src
```

### Escrever Testes
- Um teste por funcionalidade
- Use fixtures quando apropriado
- Mock dependências externas

## Padrões de Commit

Siga o formato:
```
Implementa [O QUE] para [PROBLEMA/MELHORIA]
```

Exemplos:
- `Implementa detector de SQL injection para identificar padrões de concatenação inseguros`
- `Adiciona análise de drift temporal para rastrear degradação ao longo do tempo`
- `Corrige cálculo de score de risco para refletir criticidade real`

## Áreas para Contribuição

### Alta Prioridade
- Novos detectors
- Melhorias em explicações educacionais
- Testes adicionais
- Documentação

### Média Prioridade
- Otimizações de performance
- Novos analyzers
- Integrações (Git, CI/CD)
- Dashboard web

### Baixa Prioridade
- Traduções
- Templates
- Visualizações

## Perguntas?

Abra uma issue com a tag `question` ou entre em contato através do repositório.

Obrigado por contribuir! 🎉
