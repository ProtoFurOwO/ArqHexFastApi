from fastapi import FastAPI
from core.config import settings
from infrastructure.api.usuario_controller import usuario_router


def create_usuarios_app() -> FastAPI:
    
    application = FastAPI(
        title="Microservicio de Usuarios",
        description="CRUD de Usuarios",
        version=settings.version,
        docs_url="/docs",
        redoc_url="/redoc"
    )
    
    application.include_router(usuario_router)
    
    @application.get("/")
    def root():
        return {
            "microservicio": "Usuarios",
            "puerto": settings.usuarios_port,
            "docs": "/docs"
        }
    
    @application.get("/health")
    def health():
        return {"status": "ok"}
    
    return application


app = create_usuarios_app()
