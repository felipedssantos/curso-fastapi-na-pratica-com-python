from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    app_name: str = "API de Filmes"

    app_version: str = "0.10.0"

    debug: bool = False

    database_url: str = "sqlite:///./movies.db"

    secret_key: str

    algorithm: str = "HS256"

    access_token_expire_minutes: int = 30

    cors_origins: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()  # pyright: ignore[reportCallIssue]
