from pydantic import BaseSettings


class Settings(BaseSettings):
app_name: str = "Python Backend Starter"
debug: bool = False


class Config:
env_file = ".env"


settings = Settings()