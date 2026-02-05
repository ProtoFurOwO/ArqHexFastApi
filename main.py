import uvicorn
import threading
from usuarios.infrastructure.api.v1 import create_users_app
from gateway.app import create_main_app
from core.config import settings


def run_main_server():
    """Ejecuta el servidor principal/gateway en puerto 8000"""
    app = create_main_app()
    uvicorn.run(app, host="0.0.0.0", port=settings.api_main_port, log_level="info")


def run_users_server():
    """Ejecuta el servidor de usuarios en puerto 8001"""
    app = create_users_app()
    uvicorn.run(app, host="0.0.0.0", port=settings.api_users_port, log_level="info")


def main():
    """
    Punto de entrada principal.
    Ejecuta ambos servidores en paralelo usando threads.
    """
    print("=" * 50)
    print(f"🚀 {settings.app_name} v{settings.version}")
    print("=" * 50)
    print(f"🌐 Main Gateway:  http://localhost:{settings.api_main_port}")
    print(f"   └── Docs:      http://localhost:{settings.api_main_port}/docs")
    print(f"👥 Users API:     http://localhost:{settings.api_users_port}")
    print(f"   └── Docs:      http://localhost:{settings.api_users_port}/docs")
    print("=" * 50)
    
    # Crear threads para ambos servidores
    main_thread = threading.Thread(target=run_main_server, daemon=True)
    users_thread = threading.Thread(target=run_users_server, daemon=True)
    
    # Iniciar ambos servidores
    main_thread.start()
    users_thread.start()
    
    # Mantener el programa corriendo
    try:
        main_thread.join()
        users_thread.join()
    except KeyboardInterrupt:
        print("\n👋 Servidores detenidos")


if __name__ == "__main__":
    main()

