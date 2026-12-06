"""Model User: a tabela de usuários no banco de dados."""
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


# Tabela de usuários: quem pode fazer login.
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    # E-mail único: unique=True impede dois usuários com o mesmo e-mail.
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    # Nome completo do usuário.
    full_name: Mapped[str] = mapped_column(String(100))
    # Guardamos só o hash da senha, nunca a senha em texto puro.
    hashed_password: Mapped[str] = mapped_column(String(255))
