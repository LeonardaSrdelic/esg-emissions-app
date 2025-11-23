from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "ESG Reports API"
    database_url: str = "sqlite:///./esgapp.db"

    class Config:
        env_file = ".env"


settings = Settings()
