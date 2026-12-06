"""Conexão com o banco de dados: engine, sessões e a classe base dos models."""
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import settings

# O SQLite só aceita ser usado pela thread que o criou.
# O FastAPI usa várias threads, então desligamos essa trava.
connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}

# engine: o objeto que abre a conexão com o banco (o arquivo movies.db, no SQLite).
engine = create_engine(settings.database_url, connect_args=connect_args)

# SessionLocal: fábrica de sessões. Cada requisição pega uma sessão nova daqui.
# autoflush=False: só envia as alterações ao banco quando chamamos commit().
SessionLocal = sessionmaker(bind=engine, autoflush=False)


# Classe-mãe de todos os models. É ela que informa ao SQLAlchemy quais tabelas existem.
class Base(DeclarativeBase):
    """Classe base de todos os models do banco de dados."""
