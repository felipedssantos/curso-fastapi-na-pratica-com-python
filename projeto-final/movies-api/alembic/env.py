"""Configuração do Alembic: como ele se conecta ao banco e gera as migrações."""
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

from app import models  # noqa: F401  (registers the tables in Base.metadata)
from app.config import settings
from app.database import Base

# Objeto Config do Alembic: dá acesso aos valores do alembic.ini
# Objeto com os valores do alembic.ini.
config = context.config

# A URL do banco vem das configurações da aplicação (.env), não do alembic.ini.
# O caractere "%" precisa ser duplicado porque o alembic.ini o usa para interpolação.
config.set_main_option("sqlalchemy.url", settings.database_url.replace("%", "%%"))

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# O Alembic compara esses metadados com o banco real para criar as migrações
# Metadados das tabelas. O Alembic compara com o banco para gerar as migrações.
target_metadata = Base.metadata


# Modo offline: gera o SQL sem conectar ao banco.
def run_migrations_offline() -> None:
    """Gera o SQL sem conectar ao banco de dados."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


# Modo online (o normal): conecta ao banco e aplica as migrações.
def run_migrations_online() -> None:
    """Conecta ao banco de dados e aplica as migrações."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            # O SQLite não altera tabelas diretamente, então o Alembic as recria ("batch mode")
            render_as_batch=connection.dialect.name == "sqlite",
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
