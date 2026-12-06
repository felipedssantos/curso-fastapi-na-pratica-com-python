"""Configurações da aplicação, lidas do arquivo .env ou das variáveis de ambiente."""
from pydantic_settings import BaseSettings, SettingsConfigDict


# BaseSettings lê as variáveis de ambiente e o .env e confere os tipos.
class Settings(BaseSettings):
    """Configurações da aplicação.

    Os valores são lidos das variáveis de ambiente ou do arquivo `.env`.
    As variáveis de ambiente sempre vencem o arquivo `.env`.
    """

    # Nome que aparece no título da página /docs
    app_name: str = "API de Filmes"
    # Versão da API, também mostrada no /docs
    app_version: str = "1.0.0"
    # Modo de depuração: mostra mais detalhes de erro. Em produção, deixe False.
    debug: bool = False
    # Endereço do banco. Trocar esta linha troca o banco inteiro (ex.: PostgreSQL).
    database_url: str = "sqlite:///./movies.db"

    # Autenticação (secret_key não tem valor padrão de propósito: ela precisa ser definida no arquivo .env)
    # Chave usada para assinar os tokens. Não tem valor padrão: precisa estar no .env.
    secret_key: str
    # Algoritmo que assina o token JWT. HS256 usa a secret_key.
    algorithm: str = "HS256"
    # Por quanto tempo o token de login vale, em minutos.
    access_token_expire_minutes: int = 30

    # Endereços de front-end autorizados a chamar esta API pelo navegador (CORS)
    # Endereços de front-end que podem chamar esta API pelo navegador.
    cors_origins: list[str] = ["http://localhost:3000"]

    # Diz onde ler o .env e ignora variáveis que não estão declaradas aqui.
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


# Cria a configuração uma única vez. O resto do projeto importa este objeto.
settings = Settings()
