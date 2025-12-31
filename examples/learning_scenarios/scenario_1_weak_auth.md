# Cenário Educacional 1: Autenticação Fraca

## Contexto

Uma aplicação web utiliza autenticação simples baseada em comparação direta de strings. Este cenário demonstra como esse padrão representa uma pré-vulnerabilidade.

## Código Inseguro

```python
def authenticate_user(username, password):
    if username == "admin" and password == "admin123":
        return True
    return False
```

## Por que isso é um problema?

1. **Timing Attacks**: A comparação direta de strings permite ataques de timing
2. **Sem Hashing**: Senhas em texto plano são comparadas diretamente
3. **Hardcoded Credentials**: Credenciais embutidas no código
4. **Sem Rate Limiting**: Nenhuma proteção contra brute force
5. **Sem Logging**: Não há auditoria de tentativas de login

## Impacto Real

- Ataques de força bruta podem descobrir credenciais
- Timing attacks podem revelar informações sobre autenticação
- Se o código for comprometido, credenciais são expostas
- Violação de boas práticas de segurança

## Código Corrigido

```python
import hashlib
import secrets
from datetime import datetime, timedelta
from functools import wraps

# Armazenamento seguro de senhas (hash + salt)
def hash_password(password: str, salt: bytes = None) -> tuple:
    """Hash de senha usando PBKDF2."""
    if salt is None:
        salt = secrets.token_bytes(32)
    
    hash_obj = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        100000  # 100k iterações
    )
    
    return (hash_obj, salt)

def verify_password(stored_hash: bytes, salt: bytes, password: str) -> bool:
    """Verifica senha de forma segura."""
    new_hash, _ = hash_password(password, salt)
    return secrets.compare_digest(stored_hash, new_hash)

# Rate limiting decorator
login_attempts = {}

def rate_limit(max_attempts=5, window_minutes=15):
    """Decorator para rate limiting."""
    def decorator(func):
        @wraps(func)
        def wrapper(username, *args, **kwargs):
            now = datetime.now()
            key = f"login_{username}"
            
            if key in login_attempts:
                attempts, first_attempt = login_attempts[key]
                
                # Reset se a janela expirou
                if (now - first_attempt).seconds > window_minutes * 60:
                    login_attempts[key] = [0, now]
                else:
                    if attempts >= max_attempts:
                        raise Exception("Too many login attempts. Try again later.")
                    login_attempts[key][0] += 1
            else:
                login_attempts[key] = [1, now]
            
            return func(username, *args, **kwargs)
        return wrapper
    return decorator

@rate_limit(max_attempts=5, window_minutes=15)
def authenticate_user(username: str, password: str) -> bool:
    """Autenticação segura com rate limiting."""
    # Buscar usuário e hash armazenado do banco de dados
    user = get_user_from_db(username)
    if not user:
        return False  # Não revelar se usuário existe
    
    # Verificar senha de forma segura
    return verify_password(
        user.password_hash,
        user.salt,
        password
    )
```

## Conceitos Aprendidos

1. **Hashing de Senhas**: PBKDF2, bcrypt, ou argon2
2. **Salt**: Adiciona aleatoriedade aos hashes
3. **Rate Limiting**: Previne ataques de força bruta
4. **Timing-Safe Comparison**: secrets.compare_digest()
5. **Auditoria**: Logging de tentativas de autenticação

## Exercícios Sugeridos

1. Implemente um sistema completo de autenticação seguro
2. Adicione MFA (Multi-Factor Authentication)
3. Implemente bloqueio de conta após falhas
4. Adicione CAPTCHA após múltiplas tentativas
5. Crie logs de auditoria para autenticação

## Referências

- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-3/)
- [CWE-307: Improper Restriction of Excessive Authentication Attempts](https://cwe.mitre.org/data/definitions/307.html)
