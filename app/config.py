from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str
    anthropic_api_key: str
    qdrant_url: str = "http://localhost:6333"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()    
