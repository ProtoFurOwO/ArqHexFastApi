from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from core.config import settings


def create_main_app() -> FastAPI:
    """
    Factory para crear la aplicación principal/gateway (API Main)
    Puerto: 8000
    """
    app = FastAPI(
        title=f"{settings.app_name} - Main Gateway",
        description="Gateway principal - Arquitectura Hexagonal con Microservicios",
        version=settings.version,
        docs_url="/docs",
        redoc_url="/redoc"
    )

    @app.get("/", response_class=HTMLResponse)
    def root():
        """GET / - Página principal con links a los microservicios"""
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>{settings.app_name}</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    max-width: 700px;
                    margin: 40px auto;
                    padding: 20px;
                    background: #fff;
                    color: #333;
                }}
                h1 {{
                    border-bottom: 1px solid #ccc;
                    padding-bottom: 10px;
                }}
                .service {{
                    background: #f5f5f5;
                    padding: 15px;
                    margin: 15px 0;
                    border-left: 3px solid #333;
                }}
                .service h3 {{
                    margin: 0 0 8px 0;
                }}
                a {{
                    color: #0066cc;
                }}
                .port {{
                    font-size: 12px;
                    color: #666;
                }}
                ul {{
                    margin: 8px 0;
                    padding-left: 20px;
                }}
                li {{
                    margin: 4px 0;
                }}
                hr {{
                    border: none;
                    border-top: 1px solid #eee;
                    margin: 25px 0;
                }}
                footer {{
                    color: #999;
                    font-size: 13px;
                }}
            </style>
        </head>
        <body>
            <h1>{settings.app_name}</h1>
            <p>Arquitectura Hexagonal con FastAPI - v{settings.version}</p>
            
            <div class="service">
                <h3>Main Gateway</h3>
                <span class="port">Puerto {settings.api_main_port}</span>
                <ul>
                    <li><a href="/docs">Documentación Swagger</a></li>
                    <li><a href="/redoc">Documentación ReDoc</a></li>
                    <li><a href="/health">Health Check</a></li>
                    <li><a href="/services">Lista de servicios</a></li>
                </ul>
            </div>
            
            <div class="service">
                <h3>Users API</h3>
                <span class="port">Puerto {settings.api_users_port}</span>
                <ul>
                    <li><a href="http://localhost:{settings.api_users_port}/docs" target="_blank">Documentación Swagger</a></li>
                    <li><a href="http://localhost:{settings.api_users_port}/redoc" target="_blank">Documentación ReDoc</a></li>
                    <li><a href="http://localhost:{settings.api_users_port}/health" target="_blank">Health Check</a></li>
                    <li><a href="http://localhost:{settings.api_users_port}/stats" target="_blank">Estadísticas</a></li>
                </ul>
            </div>
            
            <hr>
            <footer>FastAPI + Arquitectura Hexagonal</footer>
        </body>
        </html>
        """
        return HTMLResponse(content=html_content)

    @app.get("/health")
    def health():
        """GET /health - Health check del gateway"""
        return {
            "status": "healthy",
            "service": "main-gateway",
            "version": settings.version
        }

    @app.get("/services")
    def services():
        """GET /services - Lista de microservicios disponibles"""
        return {
            "services": [
                {
                    "name": "Main Gateway",
                    "port": settings.api_main_port,
                    "url": f"http://localhost:{settings.api_main_port}",
                    "status": "running"
                },
                {
                    "name": "Users API",
                    "port": settings.api_users_port,
                    "url": f"http://localhost:{settings.api_users_port}",
                    "endpoints": [
                        "GET /users",
                        "POST /users",
                        "GET /users/{id}",
                        "PUT /users/{id}",
                        "DELETE /users/{id}",
                        "POST /users/{id}/deactivate",
                        "POST /users/{id}/activate"
                    ]
                }
            ]
        }

    return app


app = create_main_app()
