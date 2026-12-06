from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """Transforma uma senha de texto puro para um hash seguro para ser guardado no banco de dados"""

    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Confere se uma senha em texto puro corresponde ao hash do banco de dados"""

    return password_hash.verify(plain_password, hashed_password)
