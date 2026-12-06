"""Segurança: hash de senha e criação e validação de tokens JWT."""
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from app.config import settings

# "recommended()" usa o algoritmo Argon2, uma escolha moderna e segura
# Objeto que gera e confere hashes de senha.
password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """Transforma uma senha em texto puro em um hash seguro para guardar."""
    # Guarda só o hash, nunca a senha
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Confere se uma senha em texto puro corresponde ao hash guardado."""
    # Confere a senha digitada com o hash. O hash não pode ser revertido para a senha.
    return password_hash.verify(plain_password, hashed_password)


def create_access_token(subject: str, expires_delta: timedelta | None = None) -> str:
    """Cria um JWT assinado. O subject identifica o usuário (usamos o e-mail)."""
    # Se ninguém informou o tempo de validade, usa o padrão do .env.
    if expires_delta is None:
        expires_delta = timedelta(minutes=settings.access_token_expire_minutes)

    # Conteúdo do token: "sub" é quem é o dono, "exp" é até quando o token vale.
    payload = {
        "sub": subject,
        # Hora atual (em UTC) somada ao tempo de validade.
        "exp": datetime.now(timezone.utc) + expires_delta,
    }
    # Assina o token com a SECRET_KEY
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


def decode_access_token(token: str) -> str | None:
    """Devolve o subject de um token válido, ou None se for inválido ou expirado."""
    try:
        # Confere a assinatura e a validade do token
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
    # Assinatura errada, token mal formado ou expirado: devolvemos None.
    except jwt.InvalidTokenError:
        return None

    # O "sub" guardado no token é o e-mail do usuário.
    return payload.get("sub")
