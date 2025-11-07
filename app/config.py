from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    mongodb_url: str = "mongodb://localhost:27017"
    mongodb_database: str = "delivery_logistics"
    api_title: str = "Delivery & Logistics Management System"
    api_version: str = "1.0.0"
    api_prefix: str = "/api/v1"
    api_token: str = ""
    cors_origins: list[str] = ["*"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

