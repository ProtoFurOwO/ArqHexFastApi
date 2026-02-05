from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Hexagonal Microservices"
    description: str = "API de Usuarios - Microservicios"
    version: str = "1.0.0"

    api_main_port: int = 8000    # Main/Gateway
    api_users_port: int = 8001   # Users API

    debug: bool = True

    class Config:
        env_file = ".env"


settings = Settings()
