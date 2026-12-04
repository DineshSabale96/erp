from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///dev.db"
    jwt_secret: str = "dev-only-change-me"
    jwt_minutes: int = 480
    llm_provider: str = "demo"
    model_config = {"env_file": ".env", "extra": "ignore"}

settings = Settings()
