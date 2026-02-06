from fastapi import FastAPI
from core.config import settings
from infrastructure.api.pedido_controller import pedido_router


def create_pedidos_app() -> FastAPI:
    
    application = FastAPI(
        title="Microservicio de Pedidos",
        description="CRUD de Pedidos",
        version=settings.version,
        docs_url="/docs",
        redoc_url="/redoc"
    )
    
    application.include_router(pedido_router)
    
    @application.get("/")
    def root():
        return {
            "microservicio": "Pedidos",
            "puerto": settings.pedidos_port,
            "docs": "/docs"
        }
    
    @application.get("/health")
    def health():
        return {"status": "ok"}
    
    return application


app = create_pedidos_app()
