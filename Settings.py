from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    smtp_sender: str
    smtp_app_password: str
    smtp_server: str = "smtp.gmail.com"
    smtp_port: int = 587

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

# Create a global settings instance
settings = Settings()
