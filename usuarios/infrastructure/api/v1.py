from fastapi import FastAPI
from usuarios.infrastructure.controlador import router as users_router
from usuarios.application.servicios import UserService
from usuarios.infrastructure.memory_repository import InMemoryUserRepository
from core.config import settings


def create_users_app() -> FastAPI:
    """
    Factory para crear la aplicación de usuarios (API v1)
    Puerto: 8001
    """
    app = FastAPI(
        title=f"{settings.app_name} - Users API",
        description=settings.description,
        version=settings.version,
        docs_url="/docs",
        redoc_url="/redoc"
    )

    # Incluir router de usuarios
    app.include_router(users_router)

    @app.get("/")
    def root():
        """GET / - Endpoint raíz"""
        return {
            "message": "API de Usuarios - Arquitectura Hexagonal",
            "version": settings.version,
            "docs": "/docs"
        }

    @app.get("/health")
    def health():
        """GET /health - Health check"""
        return {"status": "healthy", "service": "users"}

    @app.get("/stats")
    def stats():
        """GET /stats - Estadísticas de usuarios"""
        from usuarios.infrastructure.controlador import _user_service
        return _user_service.get_stats()

    return app


# Instancia de la app para ejecutar directamente
app = create_users_app()
