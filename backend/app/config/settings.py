from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "CareerPilot AI"
    APP_VERSION: str = "1.0.0"
    GEMINI_API_KEY: str = ""
    DATABASE_URL: str = "postgresql://careerpilot:careerpilot123@localhost:5432/careerpilot_db"

    class Config:
        env_file = ".env"


settings = Settings()