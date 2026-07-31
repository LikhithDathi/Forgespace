from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str
    app_version: str

    database_url: str

    qdrant_url: str
    qdrant_api_key: str = ""

    embedding_model: str

    llm_provider: str
    ollama_model: str

    chunk_size: int
    chunk_overlap: int

    max_upload_size: int

    log_level: str

    # Upload Configuration
    upload_directory: str = "data/uploads"
    max_upload_size_mb: int = 25
    allowed_extensions: list[str] = [
        ".pdf",
        ".txt",
        ".md",
        ".docx",
    ]

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
    )


settings = Settings()