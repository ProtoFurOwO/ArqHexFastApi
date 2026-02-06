from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configuración de la aplicación"""
    app_name: str = "Hexagonal Microservices"
    description: str = "Microservicios con Arquitectura Hexagonal"
    version: str = "1.0.0"
    
    usuarios_port: int = 8001  # Microservicio de Usuarios
    pedidos_port: int = 8002   # Microservicio de Pedidos
    debug: bool = True

    class Config:
        env_file = ".env"


settings = Settings()
