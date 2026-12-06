from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):

    app_name: str = "API de Filmes"

    app_version: str = "0.8.0"

    debug: bool = False
    
    database_url: str = "sqlite:///./movies.db"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()