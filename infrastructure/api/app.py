from fastapi import FastAPI
from core.config import settings
from infrastructure.api.usuario_controller import usuario_router
from infrastructure.api.pedido_controller import pedido_router


def create_app() -> FastAPI:
    """Factory para crear la aplicación FastAPI"""
    
    application = FastAPI(
        title=settings.app_name,
        description=settings.description,
        version=settings.version,
        docs_url="/docs",
        redoc_url="/redoc"
    )
    
    # Registrar routers
    application.include_router(usuario_router)
    application.include_router(pedido_router)
    
    @application.get("/")
    def root():
        """GET / - Endpoint raíz"""
        return {
            "app": settings.app_name,
            "version": settings.version,
            "docs": "/docs",
            "endpoints": {
                "usuarios": "/usuarios",
                "pedidos": "/pedidos"
            }
        }
    
    @application.get("/health")
    def health():
        """GET /health - Health check"""
        return {"status": "ok"}
    
    return application


# Crear instancia de la app
app = create_app()
